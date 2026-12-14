/**
 * Whitepaper reading-room section anchors.
 *
 * Headings like "8. …" / "6.1 …" / "附录 D…" get stable ids (wp-sec-8,
 * wp-sec-6-1, wp-appendix-d) derived from the title text — not from
 * document order — so adding/removing other headings does not shift them.
 *
 * Dual-hash deep links reuse the same second-# slot as studio anchors:
 *   #/vble/docs/{code}#wp-sec-8
 * Studio ids and these wp-* ids share getElementById scrolling; they do not
 * invent a second hash scheme.
 */

const APPENDIX_LETTER_RE = /^附录\s*([A-Za-z])/
const SECTION_NUM_RE = /^(\d+(?:\.\d+)*)/
/** Inline refs: §9 / §9.1 */
const INLINE_SEC_RE = /§(\d+(?:\.\d+)*)/g
/** Inline refs: 附录 D / 附录D (letter required) */
const INLINE_APPENDIX_RE = /附录\s*([A-Za-z])/g

export function sectionIdFromNumber(num: string): string {
  return `wp-sec-${num.replace(/\./g, '-')}`
}

export function appendixIdFromLetter(letter: string): string {
  return `wp-appendix-${letter.toLowerCase()}`
}

/**
 * Stable heading id from heading text. Falls back to a title-hash id when the
 * heading has no leading section number or appendix letter.
 */
export function headingAnchorId(text: string, used: Set<string>): string {
  const clean = text.replace(/[`*_~]/g, '').trim()
  let base: string | null = null

  const app = clean.match(APPENDIX_LETTER_RE)
  if (app) {
    base = appendixIdFromLetter(app[1])
  } else {
    const num = clean.match(SECTION_NUM_RE)
    if (num) base = sectionIdFromNumber(num[1])
  }

  if (!base) {
    let h = 5381
    for (let i = 0; i < clean.length; i++) h = ((h << 5) + h) + clean.charCodeAt(i)
    base = `wp-h-${(h >>> 0).toString(36)}`
  }

  let id = base
  let n = 2
  while (used.has(id)) {
    id = `${base}-${n++}`
  }
  used.add(id)
  return id
}

/** Collect stable ids for all ## / ### headings in a markdown source. */
export function collectHeadingAnchors(markdown: string): { id: string; level: 2 | 3; text: string }[] {
  const lines = markdown.split('\n')
  const list: { id: string; level: 2 | 3; text: string }[] = []
  const used = new Set<string>()
  let inCode = false
  for (const line of lines) {
    if (line.trim().startsWith('```')) {
      inCode = !inCode
      continue
    }
    if (inCode) continue
    const m = line.match(/^(#{2,3})\s+(.+?)\s*$/)
    if (!m) continue
    const level = m[1].length as 2 | 3
    const text = m[2].replace(/[`*_~]/g, '').trim()
    list.push({ id: headingAnchorId(text, used), level, text })
  }
  return list
}

/**
 * Wrap §N / 附录 X in the rendered HTML with dual-hash links to known anchors.
 * Skips text inside pre/code/a/headings. Skips § that sits right after a
 * closing </a> (cross-volume link already points at another doc).
 */
export function linkifySectionRefs(html: string, docCode: string, knownIds: Set<string>): string {
  if (!html || !docCode || knownIds.size === 0) return html

  const slots: string[] = []
  const protectedHtml = html.replace(/<(pre|code|a|h[1-6])\b[\s\S]*?<\/\1>/gi, (block) => {
    const i = slots.length
    slots.push(block)
    return `\0${i}\0`
  })

  const wrapSec = (_full: string, num: string, offset: number, src: string) => {
    const id = sectionIdFromNumber(num)
    if (!knownIds.has(id)) return _full
    // Cross-vol: [《08…》](url)**§10** → <a>…</a><strong>§10</strong>. The <a> was
    // slotted out, so skip when the nearest preceding slot is that anchor.
    const before = src.slice(Math.max(0, offset - 48), offset)
    const stripped = before.replace(/(?:\s|<\/?(?:strong|em|b|i|span)[^>]*>)+$/i, '')
    const slotMatch = stripped.match(/\0(\d+)\0$/)
    if (slotMatch && /^<a\b/i.test(slots[Number(slotMatch[1])] || '')) return _full
    const href = `#/vble/docs/${docCode}#${id}`
    return `<a class="wp-sec-link" href="${href}" data-wp-anchor="${id}">§${num}</a>`
  }

  const wrapApp = (_full: string, letter: string) => {
    const id = appendixIdFromLetter(letter)
    if (!knownIds.has(id)) return _full
    const href = `#/vble/docs/${docCode}#${id}`
    return `<a class="wp-sec-link" href="${href}" data-wp-anchor="${id}">${_full}</a>`
  }

  let linked = protectedHtml.replace(INLINE_SEC_RE, wrapSec)
  linked = linked.replace(INLINE_APPENDIX_RE, wrapApp)

  return linked.replace(/\0(\d+)\0/g, (_, i) => slots[Number(i)] ?? '')
}

/** Second-# fragment when it looks like a whitepaper section / appendix / title-hash id. */
export function extractWhitepaperSectionAnchorFromHash(
  hash: string = typeof window !== 'undefined' ? window.location.hash : ''
): string | null {
  if (!hash) return null
  const parts = hash.split('#')
  if (parts.length < 3) return null
  const raw = (parts[parts.length - 1] || '').split(/[?&]/)[0].trim()
  if (!raw) return null
  if (/^wp-(sec|appendix|h)-[\w-]+$/i.test(raw)) return raw
  return null
}
