export interface ZipEntry {
  name: string
  content: string | Uint8Array
}

const CRC_TABLE = (() => {
  const table = new Uint32Array(256)
  for (let n = 0; n < 256; n++) {
    let c = n
    for (let k = 0; k < 8; k++) {
      c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1
    }
    table[n] = c >>> 0
  }
  return table
})()

export function crc32(data: Uint8Array): number {
  let crc = 0xffffffff
  for (let i = 0; i < data.length; i++) {
    crc = CRC_TABLE[(crc ^ data[i]) & 0xff] ^ (crc >>> 8)
  }
  return (crc ^ 0xffffffff) >>> 0
}

/** Create a standard uncompressed ZIP archive with UTF-8 file names. */
export function createStoreZip(entries: ZipEntry[], date = new Date()): ArrayBuffer {
  if (entries.length > 0xffff) throw new Error('ZIP contains too many files')
  const encoder = new TextEncoder()
  const year = Math.max(1980, Math.min(2107, date.getFullYear()))
  const dosTime = (date.getHours() << 11) | (date.getMinutes() << 5) | Math.floor(date.getSeconds() / 2)
  const dosDate = ((year - 1980) << 9) | ((date.getMonth() + 1) << 5) | date.getDate()
  const flags = 0x0800

  const prepared = entries.map(entry => {
    const name = encoder.encode(entry.name.normalize('NFC'))
    const data = typeof entry.content === 'string' ? encoder.encode(entry.content) : entry.content
    if (name.length > 0xffff) throw new Error('ZIP file name is too long')
    return { name, data, crc: crc32(data) }
  })

  let localSize = 0
  let centralSize = 0
  for (const entry of prepared) {
    localSize += 30 + entry.name.length + entry.data.length
    centralSize += 46 + entry.name.length
  }
  const total = localSize + centralSize + 22
  if (total > 0xffffffff) throw new Error('ZIP archive is too large')

  const buffer = new ArrayBuffer(total)
  const bytes = new Uint8Array(buffer)
  const view = new DataView(buffer)
  let offset = 0
  const offsets: number[] = []

  for (const entry of prepared) {
    offsets.push(offset)
    view.setUint32(offset, 0x04034b50, true)
    view.setUint16(offset + 4, (3 << 8) | 20, true) // Unix; filenames remain UTF-8
    view.setUint16(offset + 6, flags, true)
    view.setUint16(offset + 8, 0, true)
    view.setUint16(offset + 10, dosTime, true)
    view.setUint16(offset + 12, dosDate, true)
    view.setUint32(offset + 14, entry.crc, true)
    view.setUint32(offset + 18, entry.data.length, true)
    view.setUint32(offset + 22, entry.data.length, true)
    view.setUint16(offset + 26, entry.name.length, true)
    view.setUint16(offset + 28, 0, true)
    bytes.set(entry.name, offset + 30)
    bytes.set(entry.data, offset + 30 + entry.name.length)
    offset += 30 + entry.name.length + entry.data.length
  }

  prepared.forEach((entry, index) => {
    view.setUint32(offset, 0x02014b50, true)
    view.setUint16(offset + 4, (3 << 8) | 20, true) // Unix; filenames remain UTF-8
    view.setUint16(offset + 6, 20, true)
    view.setUint16(offset + 8, flags, true)
    view.setUint16(offset + 10, 0, true)
    view.setUint16(offset + 12, dosTime, true)
    view.setUint16(offset + 14, dosDate, true)
    view.setUint32(offset + 16, entry.crc, true)
    view.setUint32(offset + 20, entry.data.length, true)
    view.setUint32(offset + 24, entry.data.length, true)
    view.setUint16(offset + 28, entry.name.length, true)
    view.setUint16(offset + 30, 0, true)
    view.setUint16(offset + 32, 0, true)
    view.setUint16(offset + 34, 0, true)
    view.setUint16(offset + 36, 0, true)
    view.setUint32(offset + 38, (0o100644 << 16) >>> 0, true)
    view.setUint32(offset + 42, offsets[index], true)
    bytes.set(entry.name, offset + 46)
    offset += 46 + entry.name.length
  })

  view.setUint32(offset, 0x06054b50, true)
  view.setUint16(offset + 4, 0, true)
  view.setUint16(offset + 6, 0, true)
  view.setUint16(offset + 8, prepared.length, true)
  view.setUint16(offset + 10, prepared.length, true)
  view.setUint32(offset + 12, centralSize, true)
  view.setUint32(offset + 16, localSize, true)
  view.setUint16(offset + 20, 0, true)
  return buffer
}
