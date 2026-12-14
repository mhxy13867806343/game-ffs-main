/**
 * Whitepaper reading-room section anchors.
 *
 * Headings like "8. …" / "6.1 …" / "九、…" / "附录 D…" get stable ids
 * (wp-sec-8, wp-sec-6-1, wp-sec-9, wp-appendix-d) derived from the title text —
 * not from document order — so adding/removing other headings does not shift them.
 *
 * When several headings claim the same number (e.g. VOL.22 "### 9. 马平瓜里"
 * vs "## 九、门户站点对照"), the real chapter wins: level-2 headings and
 * Chinese-numeral chapter headings are preferred; the others get a title-hash id.
 *
 * Dual-hash deep links reuse the same second-# slot as studio anchors:
 *   #/vble/docs/{code}#wp-sec-8
 * Studio ids and these wp-* ids share getElementById scrolling; they do not
 * invent a second hash scheme.
 */

const APPENDIX_LETTER_RE = /^附录\s*([A-Za-z])/
const SECTION_NUM_RE = /^(\d+(?:\.\d+)*)(?![\d-])/
const CN_CHARS = '一二三四五六七八九十'
const CN_HEADING_RE = new RegExp('^([' + CN_CHARS + ']+)[、.．]')

const CN_DIGIT: Record<string, number> = { 一: 1, 二: 2, 三: 3, 四: 4, 五: 5, 六: 6, 七: 7, 八: 8, 九: 9 }

/** 一..九十九 → number; null if not a plain Chinese numeral. */
export function chineseNumeralToNumber(s: string): number | null {
  if (!s) return null
  if (s.length === 1) {
    if (s === '十') return 10
    return CN_DIGIT[s] ?? null
  }
  const i = s.indexOf('十')
  if (i < 0) return null
  const tensPart = s.slice(0, i)
  const onesPart = s.slice(i + 1)
  const tens = tensPart === '' ? 1 : CN_DIGIT[tensPart]
  const ones = onesPart === '' ? 0 : CN_DIGIT[onesPart]
  if (!tens || ones == null || tensPart.length > 1 || onesPart.length > 1) return null
  return tens * 10 + ones
}

export function sectionIdFromNumber(num: string): string {
  return 'wp-sec-' + num.replace(/\./g, '-')
}

export function appendixIdFromLetter(letter: string): string {
  return 'wp-appendix-' + letter.toLowerCase()
}

function titleHashId(clean: string): string {
  let h = 5381
  for (let i = 0; i < clean.length; i++) h = ((h << 5) + h) + clean.charCodeAt(i)
  return 'wp-h-' + (h >>> 0).toString(36)
}

interface ParsedHeading {
  level: 2 | 3
  text: string
  base: string | null
  chinese: boolean
}

function parseHeading(level: 2 | 3, rawText: string): ParsedHeading {
  const text = rawText.replace(/[\`*_~]/g, '').trim()
  const app = text.match(APPENDIX_LETTER_RE)
  if (app) return { level, text, base: appendixIdFromLetter(app[1]), chinese: false }
  const cn = text.match(CN_HEADING_RE)
  if (cn) {
    const n = chineseNumeralToNumber(cn[1])
    if (n != null) return { level, text, base: sectionIdFromNumber(String(n)), chinese: true }
  }
  const num = text.match(SECTION_NUM_RE)
  if (num) return { level, text, base: sectionIdFromNumber(num[1]), chinese: false }
  return { level, text, base: null, chinese: false }
}

function parseHeadings(markdown: string): ParsedHeading[] {
  const list: ParsedHeading[] = []
  let inCode = false
  for (const line of markdown.split('\n')) {
    if (line.trim().startsWith('\`\`\`')) {
      inCode = !inCode
      continue
    }
    if (inCode) continue
    const m = line.match(/^(#{2,3})\s+(.+?)\s*$/)
    if (!m) continue
    list.push(parseHeading(m[1].length as 2 | 3, m[2]))
  }
  return list
}

/** Higher wins the shared section id: level-2 first, then Chinese-numeral chapters. */
function priority(h: ParsedHeading): number {
  return (h.level === 2 ? 2 : 0) + (h.chinese ? 1 : 0)
}

export interface HeadingAnchor {
  id: string
  level: 2 | 3
  text: string
}

/** Collect stable ids for all ## / ### headings in a markdown source. */
export function collectHeadingAnchors(markdown: string): HeadingAnchor[] {
  const parsed = parseHeadings(markdown)
  const owner = new Map<string, number>()
  parsed.forEach((h, i) => {
    if (!h.base) return
    const cur = owner.get(h.base)
    if (cur == null || priority(h) > priority(parsed[cur])) owner.set(h.base, i)
  })

  const used = new Set<string>()
  const out: HeadingAnchor[] = parsed.map((h, i) => {
    let base = h.base && owner.get(h.base) === i ? h.base : titleHashId(h.text)
    let id = base
    let n = 2
    while (used.has(id)) id = base + '-' + n++
    used.add(id)
    return { id, level: h.level, text: h.text }
  })
  return out
}

export function headingIdSet(markdown: string): Set<string> {
  return new Set(collectHeadingAnchors(markdown).map((h) => h.id))
}

/** Resolve a whitepaper doc code from a link href, or null if not a docs link. */
export function docCodeFromHref(href: string): string | null {
  const m = href.match(/(?:^|\/)#\/(?:vble\/)?docs\/([^#?&\s"']+)/) || href.match(/^\/(?:vble\/)?docs\/([^#?&\s"']+)/)
  if (!m) return null
  try {
    return decodeURIComponent(m[1])
  } catch {
    return m[1]
  }
}

export interface LinkifyOptions {
  /** Heading ids of another volume, if already loaded. */
  getTargetIds?: (code: string) => Set<string> | null | undefined
  /** Map a link code (maybe without numeric prefix) to the canonical doc code. */
  resolveCode?: (code: string) => string | null
}

const SLOT_OPEN = '\u0001'
const SLOT_CLOSE = '\u0002'
const SLOT_RE = /\u0001(\d+)\u0002/g

// Section reference token: §9 / §9.1 / §五 ; 第九节 / 第五节 / 第 7 节
const SEC_TOKEN = '(?:§\\s*(\\d+(?:\\.\\d+)*|[' + CN_CHARS + ']+)|第\\s*(\\d+|[' + CN_CHARS + ']+)\\s*节)'
const SEC_TOKEN_RE = new RegExp(SEC_TOKEN, 'g')
const APP_TOKEN_RE = /附录\s*([A-Za-z])/g

function tokenToSectionId(arabic: string | undefined, cn: string | undefined): string | null {
  const raw = arabic ?? cn
  if (!raw) return null
  if (/^\d/.test(raw)) return sectionIdFromNumber(raw)
  const n = chineseNumeralToNumber(raw)
  return n == null ? null : sectionIdFromNumber(String(n))
}

function firstRefIdInText(text: string): string | null {
  const plain = text.replace(/<[^>]+>/g, '')
  const cands: { at: number; id: string }[] = []
  for (const m of plain.matchAll(SEC_TOKEN_RE)) {
    const id = tokenToSectionId(m[1], m[2])
    if (id) cands.push({ at: m.index ?? 0, id })
  }
  for (const m of plain.matchAll(APP_TOKEN_RE)) {
    cands.push({ at: m.index ?? 0, id: appendixIdFromLetter(m[1]) })
  }
  if (!cands.length) return null
  cands.sort((a, b) => a.at - b.at)
  return cands[0].id
}

/**
 * Linkify §N / §五 / 第N节 / 附录 X inside one volume, and turn cross-volume
 * references (a docs link followed by §N / 附录 X, or a docs link whose text
 * names §N / 附录 X) into links that open the target volume at that section.
 * Target volume without the matching heading: left unchanged.
 */
export function linkifySectionRefs(html: string, docCode: string, knownIds: Set<string>, opts: LinkifyOptions = {}): string {
  if (!html || !docCode) return html

  // Protected chunks (code / pre / headings / anchors) are parked behind markers.
  const blocks: string[] = []
  const park = (s: string) => {
    const i = blocks.length
    blocks.push(s)
    return SLOT_OPEN + i + SLOT_CLOSE
  }
  let work = html.replace(/<(pre|code|h[1-6])\b[\s\S]*?<\/\1>/gi, (block) => park(block))

  const anchorRe = /<a\b([^>]*)>([\s\S]*?)<\/a>/gi
  let out = ''
  let pos = 0
  let m: RegExpExecArray | null
  while ((m = anchorRe.exec(work))) {
    out += work.slice(pos, m.index)
    pos = m.index + m[0].length
    const full = m[0]
    const attrs = m[1]
    const inner = m[2]

    const hrefM = attrs.match(/href\s*=\s*(["'])(.*?)\1/i)
    const href = hrefM ? hrefM[2].replace(/&amp;/g, '&') : ''
    const rawCode = href ? docCodeFromHref(href) : null
    const targetCode = rawCode ? (opts.resolveCode ? opts.resolveCode(rawCode) : rawCode) : null
    // Already has its own fragment after the route?
    const hasFragment = /#/.test(href.replace(/#\//g, ''))
    const targetIds = targetCode ? (targetCode === docCode ? knownIds : opts.getTargetIds?.(targetCode)) : null

    if (!targetCode || hasFragment || !targetIds) {
      out += park(full)
      continue
    }

    const crossHref = (id: string) => '#/vble/docs/' + targetCode + '#' + id

    // (a) §N / 附录 X written inside the link text
    const inText = firstRefIdInText(inner)
    if (inText && targetIds.has(inText)) {
      const newAttrs = attrs.replace(/href\s*=\s*(["']).*?\1/i, 'href="' + crossHref(inText) + '"')
      out += park('<a' + newAttrs + ' data-wp-cross="1" data-wp-anchor="' + inText + '">' + inner + '</a>')
      continue
    }

    // (b) §N / 附录 X immediately after the link, optionally inside ** ** / <strong>
    const after = work.slice(pos)
    const lead = after.match(/^(?:\s|<(?:strong|em|b)>|\*\*)*/)?.[0] ?? ''
    const rest = after.slice(lead.length)
    let refId: string | null = null
    let refLen = 0
    const sm = rest.match(new RegExp('^' + SEC_TOKEN))
    if (sm) {
      refId = tokenToSectionId(sm[1], sm[2])
      refLen = sm[0].length
    } else {
      const am = rest.match(/^附录\s*([A-Za-z])(?![A-Za-z])/)
      if (am) {
        refId = appendixIdFromLetter(am[1])
        refLen = am[0].length
      }
    }
    if (refId && targetIds.has(refId)) {
      const refText = rest.slice(0, refLen)
      const refLink = '<a class="wp-sec-link" href="' + crossHref(refId) + '" data-wp-cross="1" data-wp-anchor="' + refId + '">' + refText + '</a>'
      out += park(full) + park(lead + refLink)
      pos += lead.length + refLen
      anchorRe.lastIndex = pos
      continue
    }

    out += park(full)
  }
  out += work.slice(pos)
  work = out

  // Same-volume refs.
  const mk = (id: string, label: string) =>
    '<a class="wp-sec-link" href="#/vble/docs/' + docCode + '#' + id + '" data-wp-anchor="' + id + '">' + label + '</a>'

  work = work.replace(SEC_TOKEN_RE, (full, a, c) => {
    const id = tokenToSectionId(a, c)
    if (!id || !knownIds.has(id)) return full
    return mk(id, full)
  })
  work = work.replace(APP_TOKEN_RE, (full, letter) => {
    const id = appendixIdFromLetter(letter)
    if (!knownIds.has(id)) return full
    return mk(id, full)
  })

  return work.replace(SLOT_RE, (_, i) => blocks[Number(i)] ?? '')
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
