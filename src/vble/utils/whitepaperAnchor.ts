/**
 * Whitepaper reading-room section anchors.
 *
 * Headings like "8. …" / "6.1 …" / "九、…" / "附录 D…" / "A.2 …" get stable ids
 * (wp-sec-8, wp-sec-6-1, wp-sec-9, wp-appendix-d, wp-appendix-a-2) derived from the
 * title text — not from document order — so adding/removing other headings does not
 * shift them.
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

import { studioHref } from './studioRoutes'

const APPENDIX_LETTER_RE = /^附录\s*([A-Za-z])/
/** ### A.2 / ### B.3 appendix subsections (letter + dotted number). */
const APPENDIX_SUB_RE = /^([A-Za-z])\.(\d+)(?![\w.])/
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



const CN_ONES = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九']

/** 1..99 to Chinese numeral used in chapter headings; null outside that range. */
export function numberToChineseNumeral(n: number): string | null {
  if (!Number.isInteger(n) || n < 1 || n > 99) return null
  if (n < 10) return CN_ONES[n]
  if (n === 10) return '十'
  const tens = Math.floor(n / 10)
  const ones = n % 10
  const head = tens === 1 ? '十' : CN_ONES[tens] + '十'
  return ones === 0 ? head : head + CN_ONES[ones]
}

export function sectionIdFromNumber(num: string): string {
  return 'wp-sec-' + num.replace(/\./g, '-')
}

export function appendixIdFromLetter(letter: string): string {
  return 'wp-appendix-' + letter.toLowerCase()
}

/** Appendix subsection id: A.2 to wp-appendix-a-2 (from heading text, not order). */
export function appendixIdFromParts(letter: string, sub: string): string {
  return appendixIdFromLetter(letter) + '-' + sub.replace(/^\./, '')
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
  const text = rawText.replace(/[`*_~]/g, '').trim()
  const app = text.match(APPENDIX_LETTER_RE)
  if (app) return { level, text, base: appendixIdFromLetter(app[1]), chinese: false }
  // e.g.「9. 附录 A：…」/「6. 附录 A：…」— appendix letter is the stable identity
  const numberedApp = text.match(/^(\d+(?:\.\d+)*)\.\s*附录\s*([A-Za-z])/)
  if (numberedApp) return { level, text, base: appendixIdFromLetter(numberedApp[2]), chinese: false }
  const appSub = text.match(APPENDIX_SUB_RE)
  if (appSub) {
    return {
      level,
      text,
      base: appendixIdFromParts(appSub[1], appSub[2]),
      chinese: false,
    }
  }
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
    if (line.trim().startsWith('```')) {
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
  return parsed.map((h, i) => {
    const base = h.base && owner.get(h.base) === i ? h.base : titleHashId(h.text)
    let id = base
    let n = 2
    while (used.has(id)) id = base + '-' + n++
    used.add(id)
    return { id, level: h.level, text: h.text }
  })
}

export function headingIdSet(markdown: string): Set<string> {
  return new Set(collectHeadingAnchors(markdown).map((h) => h.id))
}


/** GFM-like heading slug used by hand-written TOC fragments in some volumes. */
export function gfmHeadingSlug(text: string): string {
  return text
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\s_-]/gu, '')
    .replace(/\s+/g, '-')
}

/**
 * Map GFM TOC fragments (exact and hyphen-stripped) to stable wp-* ids.
 * Duplicate slugs get -1, -2 suffixes like GitHub.
 */
export function buildHeadingSlugIdMap(markdown: string): Map<string, string> {
  const map = new Map<string, string>()
  const seen = new Map<string, number>()
  for (const h of collectHeadingAnchors(markdown)) {
    let slug = gfmHeadingSlug(h.text)
    if (!slug) continue
    const n = seen.get(slug) ?? 0
    seen.set(slug, n + 1)
    if (n > 0) slug = slug + '-' + n
    map.set(slug, h.id)
    const compact = slug.replace(/-/g, '')
    if (compact && !map.has(compact)) map.set(compact, h.id)
  }
  return map
}

/**
 * Resolve「附录 X」to a heading id in one volume.
 * Prefers wp-appendix-x; if the volume numbers the appendix as「N. 附录 X」,
 * falls back to that heading's stable id (e.g. wp-appendix-a).
 */
export function resolveAppendixLetterId(markdown: string, letter: string): string | null {
  const anchors = collectHeadingAnchors(markdown)
  const want = appendixIdFromLetter(letter)
  if (anchors.some((h) => h.id === want)) return want
  const safe = letter.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
  const re = new RegExp('附录\\s*' + safe + '(?![A-Za-z])', 'i')
  const hit = anchors.find((h) => re.test(h.text))
  return hit ? hit.id : null
}
/**
 * Id of the first level-2「门户站点对照」heading that appears after「附录 X」.
 * Used for phrases like「附录 D 之后的「门户站点对照」」.
 */
export function portalHeadingIdAfterAppendix(markdown: string, letter = 'd'): string | null {
  const anchors = collectHeadingAnchors(markdown)
  const want = resolveAppendixLetterId(markdown, letter)
  if (!want) return null
  const idx = anchors.findIndex((h) => h.id === want || h.id.startsWith(want + '-'))
  if (idx < 0) return null
  for (let i = idx + 1; i < anchors.length; i++) {
    if (anchors[i].level === 2 && /门户站点对照/.test(anchors[i].text)) return anchors[i].id
  }
  return null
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

/** Doc codes named by plain 《CODE.md》 citations (without the .md suffix). */
export function discoverBookTitleCodes(markdown: string): string[] {
  const out: string[] = []
  const seen = new Set<string>()
  for (const m of markdown.matchAll(/《([A-Za-z0-9_]+(?:\.md)?)》/g)) {
    const code = m[1].replace(/\.md$/i, '')
    if (!seen.has(code)) {
      seen.add(code)
      out.push(code)
    }
  }
  return out
}

export interface LinkifyOptions {
  /** Heading ids of another volume, if already loaded. */
  getTargetIds?: (code: string) => Set<string> | null | undefined
  /** Map a link code (maybe without numeric prefix) to the canonical doc code. */
  resolveCode?: (code: string) => string | null
  /** Map a VOL.N number (e.g. 5 from VOL.05) to the canonical doc code. */
  resolveVolumeNumber?: (n: number) => string | null
  /** Resolve「附录 X」to the real heading id (handles「N. 附录 X」hybrids). */
  resolveAppendixLetter?: (code: string, letter: string) => string | null | undefined
  /** Portal-section id after 附录 X in a volume (same or cross). */
  getPortalAfterAppendix?: (code: string, letter: string) => string | null | undefined
  /** Resolve a same-doc GFM TOC fragment (#slug) to a stable wp-* id. */
  resolveLocalSlug?: (slug: string) => string | null | undefined
}

const SLOT_OPEN = '\u0001'
const SLOT_CLOSE = '\u0002'
const SLOT_RE = /\u0001(\d+)\u0002/g

// Section reference token: §9 / §9.1 / §五 ; 第九节 / 第 7 节 / 第 6.3 节 ; see also pass 5a
const SEC_TOKEN = '(?:§\\s*(\\d+(?:\\.\\d+)*|[' + CN_CHARS + ']+)|第\\s*(\\d+(?:\\.\\d+)*|[' + CN_CHARS + ']+)\\s*节)'
const SEC_TOKEN_RE = new RegExp(SEC_TOKEN, 'g')
// Plain「附录 X」(letter only). Subsections use SHORT_APP_SUB / LIST_REF.
const APP_TOKEN_RE = /附录\s*([A-Za-z])(?![A-Za-z.])/g
// Short appendix subsection A.2 / B.3 (no「附录」prefix).
const SHORT_APP_SUB_RE = /\b([A-Za-z])\.(\d+)\b/g
// One ref in a slash list: §N, 第N节, 附录 X / 附录 A.2, or short A.2
const LIST_REF_RE = new RegExp(
  '(?:§\\s*(\\d+(?:\\.\\d+)*|[' + CN_CHARS + ']+)|第\\s*(\\d+(?:\\.\\d+)*|[' + CN_CHARS + ']+)\\s*节|附录\\s*([A-Za-z])(\\.\\d+)?|\\b([A-Za-z])\\.(\\d+)\\b)',
  'g'
)
const AFTER_PORTAL_RE = /^附录\s*([A-Za-z])\s*之后的「门户站点对照」/
const BOOK_TITLE_RE = /《([A-Za-z0-9_]+(?:\.md)?)》/g
const PARALLEL_LIST_RE = new RegExp(
  '第\\s*([' + CN_CHARS + ']+)\\s*[、，,]\\s*([' + CN_CHARS + ']+)\\s*节',
  'g'
)
const PARALLEL_RANGE_RE = new RegExp(
  '第\\s*([' + CN_CHARS + ']+)\\s*[～~到至]\\s*([' + CN_CHARS + ']+)\\s*节',
  'g'
)
const LEAD_FMT = /^(?:\s|<(?:strong|em|b)>|\*\*)*/

/** Bare Chinese chapter numeral; LEAD_FMT may already have consumed opening bold/italic tags. */
const BARE_CN_NUM_RE = new RegExp(
  '^([' + CN_CHARS + ']+)(?!\\s*节|[' + CN_CHARS + '])'
)
const BARE_CN_CLOSE_RE = /^(?:<\/(?:strong|em|b)>|\*\*)*/
const VOL_NUM_RE = /VOL\.?\s*0*(\d{1,2})(?!\d)/gi
const BENJUAN_BARE_CN_RE = new RegExp(
  '本卷\\s*((?:<(?:strong|em|b)>)*)([' + CN_CHARS + ']+)((?:</(?:strong|em|b)>)*)(?!\\s*节)',
  'g'
)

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
  for (const m of plain.matchAll(SHORT_APP_SUB_RE)) {
    cands.push({ at: m.index ?? 0, id: appendixIdFromParts(m[1], m[2]) })
  }
  if (!cands.length) return null
  cands.sort((a, b) => a.at - b.at)
  return cands[0].id
}

function crossHref(code: string, id: string): string {
  return '#/vble/docs/' + code + '#' + id
}

function mkCross(code: string, id: string, label: string): string {
  return (
    '<a class="wp-sec-link" href="' +
    crossHref(code, id) +
    '" data-wp-cross="1" data-wp-anchor="' +
    id +
    '">' +
    label +
    '</a>'
  )
}

function mkSame(docCode: string, id: string, label: string): string {
  return (
    '<a class="wp-sec-link" href="#/vble/docs/' +
    docCode +
    '#' +
    id +
    '" data-wp-anchor="' +
    id +
    '">' +
    label +
    '</a>'
  )
}

/** Volume-only link (no section fragment) for a plain book title. */
function mkVol(code: string, label: string): string {
  return '<a class="wp-doc-link" href="#/vble/docs/' + code + '" data-wp-cross="1">' + label + '</a>'
}

/** Resolve a list-ref match to a heading id, or null if it should stay plain. */
function listRefToId(m: RegExpExecArray): string | null {
  if (m[5] && m[6]) {
    // Short A.2
    return appendixIdFromParts(m[5], m[6])
  }
  if (m[3]) {
    // 附录 X or 附录 A.2
    if (m[4]) return appendixIdFromParts(m[3], m[4].replace(/^\./, ''))
    return appendixIdFromLetter(m[3])
  }
  return tokenToSectionId(m[1], m[2])
}

/**
 * Rewrite a slash-separated ref list against knownIds.
 * Returns null when nothing was linked.
 */
function linkifyRefList(listText: string, targetCode: string, knownIds: Set<string>, cross: boolean): string | null {
  let out = ''
  let pos = 0
  let linked = false
  LIST_REF_RE.lastIndex = 0
  let m: RegExpExecArray | null
  while ((m = LIST_REF_RE.exec(listText))) {
    out += listText.slice(pos, m.index)
    const id = listRefToId(m)
    if (id && knownIds.has(id)) {
      out += cross ? mkCross(targetCode, id, m[0]) : mkSame(targetCode, id, m[0])
      linked = true
    } else {
      out += m[0]
    }
    pos = m.index + m[0].length
  }
  out += listText.slice(pos)
  return linked ? out : null
}

/** Leading format wrappers + a ref list (one or more § / 附录 / 第N节, slash-separated). */
function matchLeadAndRefList(after: string): { lead: string; list: string; len: number } | null {
  const lead = after.match(LEAD_FMT)?.[0] ?? ''
  const rest = after.slice(lead.length)
  LIST_REF_RE.lastIndex = 0
  const first = LIST_REF_RE.exec(rest)
  if (!first || first.index !== 0) return null
  let end = first[0].length
  // Consume " / §N" tails
  while (true) {
    const tail = rest.slice(end)
    const sep = tail.match(/^(\s*[／/]\s*)/)
    if (!sep) break
    LIST_REF_RE.lastIndex = 0
    const next = LIST_REF_RE.exec(tail.slice(sep[1].length))
    if (!next || next.index !== 0) break
    end += sep[1].length + next[0].length
  }
  return { lead, list: rest.slice(0, end), len: lead.length + end }
}

/**
 * Linkify §N / §五 / 第N节 / 附录 X inside one volume, and turn cross-volume
 * references (docs links, or plain 《CODE.md》 titles) into links that open the
 * named volume at that section. Target volume without the matching heading:
 * left unchanged — never fall back to the current volume.
 */
/** Leading format wrappers + a bare Chinese chapter numeral (e.g. bold 八). */
function matchLeadAndBareCn(after: string): { lead: string; num: string; close: string; id: string; len: number } | null {
  const lead = after.match(LEAD_FMT)?.[0] ?? ''
  const rest = after.slice(lead.length)
  const m = rest.match(BARE_CN_NUM_RE)
  if (!m) return null
  const n = chineseNumeralToNumber(m[1])
  if (n == null) return null
  const close = rest.slice(m[0].length).match(BARE_CN_CLOSE_RE)?.[0] ?? ''
  return {
    lead,
    num: m[1],
    close,
    id: sectionIdFromNumber(String(n)),
    len: lead.length + m[0].length + close.length,
  }
}

/** Nearest preceding book title or VOL.N before a 该卷 reference. */
function resolvePriorVolumeCode(
  before: string,
  resolve: (raw: string | null | undefined) => string | null,
  resolveVolumeNumber?: (n: number) => string | null
): string | null {
  type Cand = { at: number; code: string }
  const cands: Cand[] = []
  BOOK_TITLE_RE.lastIndex = 0
  let bm: RegExpExecArray | null
  while ((bm = BOOK_TITLE_RE.exec(before))) {
    const code = resolve(bm[1])
    if (code) cands.push({ at: bm.index, code })
  }
  VOL_NUM_RE.lastIndex = 0
  let vm: RegExpExecArray | null
  while ((vm = VOL_NUM_RE.exec(before))) {
    const n = Number(vm[1])
    const code = resolveVolumeNumber?.(n) ?? null
    if (code) cands.push({ at: vm.index, code })
  }
  if (!cands.length) return null
  cands.sort((a, b) => a.at - b.at)
  return cands[cands.length - 1].code
}

export function linkifySectionRefs(html: string, docCode: string, knownIds: Set<string>, opts: LinkifyOptions = {}): string {
  if (!html || !docCode) return html

  const blocks: string[] = []
  const park = (s: string) => {
    const i = blocks.length
    blocks.push(s)
    return SLOT_OPEN + i + SLOT_CLOSE
  }
  let work = html
  // Studio deep links from <code>#id</code> before code parking
  work = work.replace(/<code>(#[A-Za-z][\w-]{1,120})<\/code>/g, (full, hashId) => {
    const id = String(hashId).slice(1)
    const href = studioHref(id)
    if (!href) return full
    return park(
      '<a class="wp-studio-link" href="' +
        href +
        '" data-wp-studio="' +
        id +
        '"><code>' +
        hashId +
        '</code></a>'
    )
  })
  work = work.replace(/<(pre|code|h[1-6])\b[\s\S]*?<\/\1>/gi, (block) => park(block))


  // ---- 0) Same-doc GFM TOC fragments (#一系统… / #21-形态…) -> wp-* ----
  if (opts.resolveLocalSlug) {
    work = work.replace(/<a\b([^>]*?)href\s*=\s*(["'])#([^"'\/#][^"']*)\2([^>]*)>([\s\S]*?)<\/a>/gi, (full, _pre, _q, slug, _post, inner) => {
      let raw = String(slug).trim()
      try {
        raw = decodeURIComponent(raw)
      } catch {
        /* keep raw */
      }
      if (!raw || /^wp-(sec|appendix|h)-/i.test(raw)) return park(full)
      const mapped = opts.resolveLocalSlug?.(raw) ?? opts.resolveLocalSlug?.(raw.replace(/-/g, '')) ?? null
      if (mapped && knownIds.has(mapped)) {
        return park(mkSame(docCode, mapped, inner))
      }
      // Explicit HTML ids (VOL.17/27 source-*, chapter-N, contents) need dual-hash under Vue hash routing.
      if (/^[A-Za-z][\w-]{0,120}$/.test(raw)) {
        return park(mkSame(docCode, raw, inner))
      }
      return park(full)
    })
  }

  const resolve = (raw: string | null | undefined): string | null => {
    if (!raw) return null
    const code = raw.replace(/\.md$/i, '')
    return opts.resolveCode ? opts.resolveCode(code) : code
  }

  // ---- 1) Existing <a> docs links: fragment-less links + following refs ----
  {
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
      const targetCode = resolve(href ? docCodeFromHref(href) : null)
      const hasFragment = /#/.test(href.replace(/#\//g, ''))
      const targetIds = targetCode ? (targetCode === docCode ? knownIds : opts.getTargetIds?.(targetCode)) : null

      if (!targetCode || hasFragment || !targetIds) {
        out += park(full)
        continue
      }

      // (a) §N / 附录 X written inside the link text
      const inText = firstRefIdInText(inner)
      if (inText && targetIds.has(inText)) {
        const newAttrs = attrs.replace(/href\s*=\s*(["']).*?\1/i, 'href="' + crossHref(targetCode, inText) + '"')
        out += park('<a' + newAttrs + ' data-wp-cross="1" data-wp-anchor="' + inText + '">' + inner + '</a>')
        continue
      }

      // (b/c) Refs right after the link: portal-after phrase, or § / 附录 / slash list
      const after = work.slice(pos)
      const lead0 = after.match(LEAD_FMT)?.[0] ?? ''
      const portalPhrase = after.slice(lead0.length).match(AFTER_PORTAL_RE)
      if (portalPhrase) {
        const id = opts.getPortalAfterAppendix?.(targetCode, portalPhrase[1]) ?? null
        if (id) {
          out += park(full) + park(lead0 + mkCross(targetCode, id, portalPhrase[0]))
          pos += lead0.length + portalPhrase[0].length
          anchorRe.lastIndex = pos
          continue
        }
      }

      const refMatch = matchLeadAndRefList(after)
      if (refMatch) {
        const afterList = after.slice(refMatch.len)
        if (/^\s*之后的「门户站点对照」/.test(afterList) && /^附录\s*[A-Za-z]$/.test(refMatch.list.trim())) {
          const letter = refMatch.list.match(/附录\s*([A-Za-z])/)?.[1]
          const id = letter ? opts.getPortalAfterAppendix?.(targetCode, letter) ?? null : null
          const phrase = after.slice(refMatch.lead.length).match(AFTER_PORTAL_RE)?.[0]
          if (id && phrase) {
            out += park(full) + park(refMatch.lead + mkCross(targetCode, id, phrase))
            pos += refMatch.lead.length + phrase.length
            anchorRe.lastIndex = pos
            continue
          }
        }
        const linked = linkifyRefList(refMatch.list, targetCode, targetIds, true)
        if (linked) {
          out += park(full) + park(refMatch.lead + linked)
          pos += refMatch.len
          anchorRe.lastIndex = pos
          continue
        }
      }

      out += park(full)
    }
    out += work.slice(pos)
    work = out
  }

  // ---- 2b) 「该卷 §N / 附录 X」 → nearest preceding 《CODE》 or VOL.N ----
  {
    let out = ''
    let pos = 0
    const gaijuanRe = /该卷/g
    let gm: RegExpExecArray | null
    while ((gm = gaijuanRe.exec(work))) {
      out += work.slice(pos, gm.index)
      const after = work.slice(gm.index + gm[0].length)
      const targetCode = resolvePriorVolumeCode(
        work.slice(0, gm.index),
        resolve,
        opts.resolveVolumeNumber
      )
      const refMatch = matchLeadAndRefList(after)
      const bareCn = !refMatch ? matchLeadAndBareCn(after) : null
      if (targetCode && targetCode !== docCode && refMatch) {
        const targetIds = opts.getTargetIds?.(targetCode) ?? null
        let body = refMatch.list
        if (targetIds) {
          const linked = linkifyRefList(refMatch.list, targetCode, targetIds, true)
          if (linked) body = linked
        }
        out += park(gm[0] + refMatch.lead + body)
        pos = gm.index + gm[0].length + refMatch.len
        gaijuanRe.lastIndex = pos
        continue
      }
      if (targetCode && targetCode !== docCode && bareCn) {
        const targetIds = opts.getTargetIds?.(targetCode) ?? null
        if (targetIds && targetIds.has(bareCn.id)) {
          out += park(gm[0] + bareCn.lead + mkCross(targetCode, bareCn.id, bareCn.num) + bareCn.close)
        } else {
          out += park(gm[0] + bareCn.lead + bareCn.num + bareCn.close)
        }
        pos = gm.index + gm[0].length + bareCn.len
        gaijuanRe.lastIndex = pos
        continue
      }
      out += gm[0]
      pos = gm.index + gm[0].length
    }
    out += work.slice(pos)
    work = out
  }


  // ---- 2) Plain 《CODE.md》 + following refs (never fall back to current vol) ----
  {
    let out = ''
    let pos = 0
    BOOK_TITLE_RE.lastIndex = 0
    let m: RegExpExecArray | null
    while ((m = BOOK_TITLE_RE.exec(work))) {
      // Skip if this title sits inside an already-parked slot marker area — titles
      // inside parked <a> were removed from work. Still skip if immediately after '['
      // leftovers (shouldn't happen post-marked for linked titles).
      out += work.slice(pos, m.index)
      const title = m[0]
      const targetCode = resolve(m[1])
      const after = work.slice(m.index + title.length)
      if (!targetCode || targetCode === docCode) {
        // Same-volume book title: leave title plain; refs handled later as same-vol
        // only when not claimed here. If same volume, still allow following refs as
        // same-volume via later pass — do not treat as cross.
        out += title
        pos = m.index + title.length
        continue
      }
      const targetIds = opts.getTargetIds?.(targetCode) ?? null
      // targetIds may be null when the volume is known but not yet loaded; still
      // park following refs below so same-volume cannot claim them.

      // 「附录 D 之后的「门户站点对照」」
      const lead0 = after.match(LEAD_FMT)?.[0] ?? ''
      const portalPhrase = after.slice(lead0.length).match(AFTER_PORTAL_RE)
      if (portalPhrase) {
        const id = opts.getPortalAfterAppendix?.(targetCode, portalPhrase[1]) ?? null
        if (id) {
          out += park(mkVol(targetCode, title)) + park(lead0 + mkCross(targetCode, id, portalPhrase[0]))
          pos = m.index + title.length + lead0.length + portalPhrase[0].length
          BOOK_TITLE_RE.lastIndex = pos
          continue
        }
      }

      const refMatch = matchLeadAndRefList(after)
      if (refMatch) {
        const afterList = after.slice(refMatch.len)
        if (/^\s*之后的「门户站点对照」/.test(afterList) && /^附录\s*[A-Za-z]$/.test(refMatch.list.trim())) {
          const letter = refMatch.list.match(/附录\s*([A-Za-z])/)?.[1]
          const id = letter ? opts.getPortalAfterAppendix?.(targetCode, letter) ?? null : null
          const phrase = after.slice(refMatch.lead.length).match(AFTER_PORTAL_RE)?.[0]
          if (id && phrase) {
            out += park(mkVol(targetCode, title)) + park(refMatch.lead + mkCross(targetCode, id, phrase))
            pos = m.index + title.length + refMatch.lead.length + phrase.length
            BOOK_TITLE_RE.lastIndex = pos
            continue
          }
        }
        // Always park the following ref list for a resolved foreign volume so the
        // same-volume pass cannot claim it (no current-volume fallback).
        let body = refMatch.list
        if (targetIds) {
          const linked = linkifyRefList(refMatch.list, targetCode, targetIds, true)
          if (linked) body = linked
        }
        out += park(mkVol(targetCode, title)) + park(refMatch.lead + body)
        pos = m.index + title.length + refMatch.len
        BOOK_TITLE_RE.lastIndex = pos
        continue
      }

      // Bare Chinese chapter numeral after the book title: 《24_...》**八**
      const bareCn = matchLeadAndBareCn(after)
      if (bareCn) {
        if (targetIds && targetIds.has(bareCn.id)) {
          out += park(mkVol(targetCode, title)) + park(bareCn.lead + mkCross(targetCode, bareCn.id, bareCn.num) + bareCn.close)
        } else {
          // Park so same-volume cannot claim a foreign volume's bare numeral.
          out += park(mkVol(targetCode, title)) + park(bareCn.lead + bareCn.num + bareCn.close)
        }
        pos = m.index + title.length + bareCn.len
        BOOK_TITLE_RE.lastIndex = pos
        continue
      }

      out += park(mkVol(targetCode, title))
      pos = m.index + title.length
    }
    out += work.slice(pos)
    work = out
  }

  // ---- 2c) 「VOL.15 §3 / 附录 A」and bare VOL.N → named volume (same or cross) ----
  {
    let out = ''
    let pos = 0
    VOL_NUM_RE.lastIndex = 0
    let vm: RegExpExecArray | null
    while ((vm = VOL_NUM_RE.exec(work))) {
      out += work.slice(pos, vm.index)
      const volLabel = vm[0]
      const n = Number(vm[1])
      const targetCode = opts.resolveVolumeNumber?.(n) ?? null
      const after = work.slice(vm.index + volLabel.length)
      const refMatch = matchLeadAndRefList(after)
      const bareCn = !refMatch ? matchLeadAndBareCn(after) : null
      if (!targetCode) {
        out += volLabel
        pos = vm.index + volLabel.length
        continue
      }
      const targetIds = targetCode === docCode ? knownIds : opts.getTargetIds?.(targetCode) ?? null
      const cross = targetCode !== docCode
      const volLink = park(mkVol(targetCode, volLabel))
      if (refMatch) {
        let body = refMatch.list
        if (targetIds) {
          const linked = linkifyRefList(refMatch.list, targetCode, targetIds, cross)
          if (linked) body = linked
        }
        // Always park following refs for a resolved VOL.N so a later same-volume
        // pass cannot steal a foreign volume's § list.
        out += volLink + park(refMatch.lead + body)
        pos = vm.index + volLabel.length + refMatch.len
        VOL_NUM_RE.lastIndex = pos
        continue
      }
      if (bareCn) {
        if (targetIds && targetIds.has(bareCn.id)) {
          const mk = cross ? mkCross : mkSame
          out += volLink + park(bareCn.lead + mk(targetCode, bareCn.id, bareCn.num) + bareCn.close)
        } else {
          out += volLink + park(bareCn.lead + bareCn.num + bareCn.close)
        }
        pos = vm.index + volLabel.length + bareCn.len
        VOL_NUM_RE.lastIndex = pos
        continue
      }
      // Bare VOL.N with no following §/附录 — volume doc link (VOL.25 §8 cross-volume path).
      out += volLink
      pos = vm.index + volLabel.length
    }
    out += work.slice(pos)
    work = out
  }

  // ---- 2d) 「NN 卷 §N」 / 「NN 卷 附录 X」 → named volume (e.g. 「13 卷 §1」, 「05 卷 §1.2」) ----
  // Same rule as VOL.N above: refs right after「NN 卷」resolve against the named volume
  // and are parked so the same-volume pass cannot claim them. Never fall back to the
  // current volume. Bare「NN 卷」without a following ref stays plain (「27 卷白皮书」
  // is a count, not a volume reference).
  {
    let out = ''
    let pos = 0
    const NN_JUAN_RE = /(?<![\d.０-９A-Za-z])(\d{1,2})\s*卷/g
    let jm: RegExpExecArray | null
    while ((jm = NN_JUAN_RE.exec(work))) {
      out += work.slice(pos, jm.index)
      const label = jm[0]
      const n = Number(jm[1])
      const targetCode = n >= 1 && n <= 27 ? opts.resolveVolumeNumber?.(n) ?? null : null
      const after = work.slice(jm.index + label.length)
      const refMatch = matchLeadAndRefList(after)
      if (!targetCode || !refMatch) {
        out += label
        pos = jm.index + label.length
        continue
      }
      const targetIds = targetCode === docCode ? knownIds : opts.getTargetIds?.(targetCode) ?? null
      const cross = targetCode !== docCode
      let body = refMatch.list
      if (targetIds) {
        const linked = linkifyRefList(refMatch.list, targetCode, targetIds, cross)
        if (linked) body = linked
      }
      out += park(label) + park(refMatch.lead + body)
      pos = jm.index + label.length + refMatch.len
      NN_JUAN_RE.lastIndex = pos
    }
    out += work.slice(pos)
    work = out
  }

  // ---- 2e) 出处 cells that name one other volume: later refs in the same cell ----
  // e.g. VOL.18 §9.2「VOL.19 文首页眉、§6 / §7 / §10、SKR-AC-01/02/05」and
  // 「VOL.19 §8.1、SKR-AC-04、§9.2」: the § list continues after「、」and other items,
  // so it belongs to the volume named earlier in that cell. Only the cell that carries
  // the volume name is scoped; cells that also say「本卷」or name more than one other
  // volume are left alone. Missing headings in the named volume stay plain (parked),
  // never fall back to the current volume.
  {
    const expand = (s: string) => {
      for (let g = 0; g < 16 && s.includes(SLOT_OPEN); g++) s = s.replace(SLOT_RE, (_, i) => blocks[Number(i)] ?? '')
      return s
    }
    const VOL_ANY_RE = /VOL\.?\s*0*(\d{1,2})(?!\d)|《(\d\d)_[^》]*》|(?<![\d.０-９A-Za-z])(\d{1,2})\s*卷(?=\s*(?:§|第|附录|文首))/gi
    work = work.replace(/<td\b[^>]*>[\s\S]*?<\/td>/gi, (cell) => {
      const exp = expand(cell)
      const codes = new Set<string>()
      let sawSelf = false
      VOL_ANY_RE.lastIndex = 0
      let vm: RegExpExecArray | null
      while ((vm = VOL_ANY_RE.exec(exp))) {
        const n = Number(vm[1] ?? vm[2] ?? vm[3])
        const code = n >= 1 && n <= 27 ? opts.resolveVolumeNumber?.(n) ?? null : null
        if (!code) continue
        if (code === docCode) sawSelf = true
        else codes.add(code)
      }
      if (codes.size !== 1 || sawSelf || exp.includes('本卷')) return cell
      const targetCode = [...codes][0]
      const targetIds = opts.getTargetIds?.(targetCode) ?? null
      if (!targetIds) return cell
      // Start after the first volume mention in the cell.
      VOL_ANY_RE.lastIndex = 0
      const first = VOL_ANY_RE.exec(exp)
      if (!first) return cell
      const head = exp.slice(0, first.index + first[0].length)
      const tail = exp.slice(first.index + first[0].length)
      let changed = false
      let out = ''
      let pos = 0
      const tokRe = new RegExp('<a\\b[^>]*>[\\s\\S]*?<\\/a>|<[^>]+>|' + LIST_REF_RE.source, 'gi')
      let tm: RegExpExecArray | null
      while ((tm = tokRe.exec(tail))) {
        if (tm[0].startsWith('<')) continue
        const id = listRefToId(tm as RegExpExecArray)
        out += tail.slice(pos, tm.index)
        if (id && targetIds.has(id)) out += mkCross(targetCode, id, tm[0])
        else out += tm[0]
        changed = true
        pos = tm.index + tm[0].length
      }
      if (!changed) return cell
      out += tail.slice(pos)
      return park(head + out)
    })
  }

  // ---- 3) Same-volume「附录 D 之后的「门户站点对照」」 ----
  {
    const AFTER_PORTAL_G = /附录\s*([A-Za-z])\s*之后的「门户站点对照」/g
    work = work.replace(AFTER_PORTAL_G, (full, letter) => {
      const id = opts.getPortalAfterAppendix?.(docCode, letter) ?? null
      if (!id) return full
      return park(mkSame(docCode, id, full))
    })
  }

  // ---- 4) Same-volume parallel「第X、Y节」「第X～Y节」(ranges expand middle numerals) ----
  work = work.replace(PARALLEL_LIST_RE, (full, a, b) => {
    const n1 = chineseNumeralToNumber(a)
    const n2 = chineseNumeralToNumber(b)
    if (n1 == null || n2 == null) return full
    const id1 = sectionIdFromNumber(String(n1))
    const id2 = sectionIdFromNumber(String(n2))
    const p1 = knownIds.has(id1) ? mkSame(docCode, id1, a) : a
    const p2 = knownIds.has(id2) ? mkSame(docCode, id2, b) : b
    if (p1 === a && p2 === b) return full
    const sep = full.includes('、') ? '、' : full.includes('，') ? '，' : ','
    return park('第' + p1 + sep + p2 + '节')
  })
  work = work.replace(PARALLEL_RANGE_RE, (full, a, b) => {
    const n1 = chineseNumeralToNumber(a)
    const n2 = chineseNumeralToNumber(b)
    if (n1 == null || n2 == null) return full
    const lo = Math.min(n1, n2)
    const hi = Math.max(n1, n2)
    const sep = full.match(/[～~到至]/)?.[0] || '～'
    const parts: string[] = []
    let linked = false
    for (let n = lo; n <= hi; n++) {
      const label = numberToChineseNumeral(n)
      if (!label) return full
      const id = sectionIdFromNumber(String(n))
      if (knownIds.has(id)) {
        parts.push(mkSame(docCode, id, label))
        linked = true
      } else {
        parts.push(label)
      }
    }
    if (!linked) return full
    return park('第' + parts.join(sep) + '节')
  })

  // ---- 4b) Same-volume「本卷 八 / 本卷 **八**」bare Chinese chapter numerals ----
  work = work.replace(BENJUAN_BARE_CN_RE, (full, open, num, close) => {
    const n = chineseNumeralToNumber(num)
    if (n == null) return full
    const id = sectionIdFromNumber(String(n))
    if (!knownIds.has(id)) return full
    const sp = full.match(/^本卷(\s*)/)?.[1] ?? ' '
    return park('本卷' + sp + open + mkSame(docCode, id, num) + close)
  })

  // ---- 4c) 附录 A（9.1 / 9.2） ----
  // 附录 A（9.1 / 9.2）— letter via appendix id; paren decimals as section ids
  work = work.replace(/附录\s*([A-Za-z])\s*[（(]([^）)]+)[）)]/g, (full, letter, inner) => {
    const appId =
      opts.resolveAppendixLetter?.(docCode, letter) ??
      (knownIds.has(appendixIdFromLetter(letter)) ? appendixIdFromLetter(letter) : null)
    let linkedApp = false
    let out = full
    if (appId && knownIds.has(appId)) {
      const label = full.match(/^附录\s*[A-Za-z]/)?.[0] ?? ('附录 ' + letter)
      out = full.replace(label, mkSame(docCode, appId, label))
      linkedApp = true
    }
    const linkedInner = inner.replace(/\d+(?:\.\d+)*/g, (num: string) => {
      const id = sectionIdFromNumber(num)
      if (!knownIds.has(id)) return num
      return mkSame(docCode, id, num)
    })
    if (linkedInner === inner && !linkedApp) return full
    if (linkedInner !== inner) {
      out = out.replace(inner, linkedInner)
    }
    return park(out)
  })

  // ---- 5a0) §4、§6、9.3 — bare decimals in a § / 顿号 list ----
  work = work.replace(/§(\s*)(\d+(?:\.\d+)*)((?:\s*[、，,/／]\s*(?:§\s*)?\d+(?:\.\d+)*)+)/g, (full, sp0, first, rest) => {
    const id0 = sectionIdFromNumber(first)
    let out = knownIds.has(id0) ? mkSame(docCode, id0, '§' + sp0 + first) : '§' + sp0 + first
    let any = knownIds.has(id0)
    out += rest.replace(/([、，,/／]\s*)(?:§(\s*))?(\d+(?:\.\d+)*)/g, (seg: string, sep: string, sp: string, num: string) => {
      const id = sectionIdFromNumber(num)
      if (!knownIds.has(id)) return seg
      any = true
      const label = sp != null ? '§' + sp + num : num
      return sep + mkSame(docCode, id, label)
    })
    return any ? park(out) : full
  })

  // ---- 5a) Same-volume「见 6.3 节」(no 第/§ prefix) ----
  work = work.replace(/见(\s*)(\d+(?:\.\d+)*)(\s*节)/g, (full, sp, num, jie) => {
    const id = sectionIdFromNumber(num)
    if (!knownIds.has(id)) return full
    return park('见' + sp + mkSame(docCode, id, num + jie))
  })

  // ---- 5) Same-volume individual refs ----
  work = work.replace(SEC_TOKEN_RE, (full, a, c) => {
    const id = tokenToSectionId(a, c)
    if (!id || !knownIds.has(id)) return full
    return mkSame(docCode, id, full)
  })
  // ---- 5b) 附录 B / C (bare letters after the first 附录) ----
  work = work.replace(/(附录\s*)([A-Za-z])((?:\s*[／/]\s*[A-Za-z](?![A-Za-z.\d]))+)/g, (full, prefix, first, rest) => {
    const id0 = appendixIdFromLetter(first)
    let out = knownIds.has(id0) ? mkSame(docCode, id0, prefix + first) : prefix + first
    let any = knownIds.has(id0)
    out += rest.replace(/([／/]\s*)([A-Za-z])/g, (seg: string, sep: string, letter: string) => {
      const id = appendixIdFromLetter(letter)
      if (!knownIds.has(id)) return seg
      any = true
      return sep + mkSame(docCode, id, letter)
    })
    return any ? park(out) : full
  })

  work = work.replace(APP_TOKEN_RE, (full, letter) => {
    const id = appendixIdFromLetter(letter)
    if (!knownIds.has(id)) return full
    return mkSame(docCode, id, full)
  })

  // 附录 A.2 (with subsection number) to wp-appendix-a-2
  work = work.replace(/附录\s*([A-Za-z])\.(\d+)/g, (full, letter, sub) => {
    const id = appendixIdFromParts(letter, sub)
    if (!knownIds.has(id)) return full
    return mkSame(docCode, id, full)
  })
  // Short A.2 / B.3 without 附录 prefix
  work = work.replace(SHORT_APP_SUB_RE, (full, letter, sub) => {
    const id = appendixIdFromParts(letter, sub)
    if (!knownIds.has(id)) return full
    return mkSame(docCode, id, full)
  })
  // Nested parks happen when <code> inside <a> is parked first, then the <a>
  // (still containing a slot marker) is parked — expand until stable.
  for (let guard = 0; guard < 16 && work.includes(SLOT_OPEN); guard++) {
    work = work.replace(SLOT_RE, (_, i) => blocks[Number(i)] ?? '')
  }
  return work
}

/** Second-# fragment: wp-* section ids, or same-doc HTML ids (source-*, chapter-*, contents). */
export function extractWhitepaperSectionAnchorFromHash(
  hash: string = typeof window !== 'undefined' ? window.location.hash : ''
): string | null {
  if (!hash) return null
  const parts = hash.split('#')
  if (parts.length < 3) return null
  const raw = (parts[parts.length - 1] || '').split(/[?&]/)[0].trim()
  if (!raw) return null
  if (/^wp-(sec|appendix|h)-[\w-]+$/i.test(raw)) return raw
  // Same-doc HTML ids share the dual-hash slot on docs pages (source-*, chapter-*, contents).
  if (/^[A-Za-z][\w-]{0,120}$/.test(raw)) return raw
  return null
}
