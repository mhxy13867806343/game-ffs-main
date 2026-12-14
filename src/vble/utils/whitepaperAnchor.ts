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
  const text = rawText.replace(/[`*_~]/g, '').trim()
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

/**
 * Id of the first level-2「门户站点对照」heading that appears after「附录 X」.
 * Used for phrases like「附录 D 之后的「门户站点对照」」.
 */
export function portalHeadingIdAfterAppendix(markdown: string, letter = 'd'): string | null {
  const anchors = collectHeadingAnchors(markdown)
  const want = appendixIdFromLetter(letter)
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
  /** Portal-section id after 附录 X in a volume (same or cross). */
  getPortalAfterAppendix?: (code: string, letter: string) => string | null | undefined
}

const SLOT_OPEN = '\u0001'
const SLOT_CLOSE = '\u0002'
const SLOT_RE = /\u0001(\d+)\u0002/g

// Section reference token: §9 / §9.1 / §五 ; 第九节 / 第五节 / 第 7 节
const SEC_TOKEN = '(?:§\\s*(\\d+(?:\\.\\d+)*|[' + CN_CHARS + ']+)|第\\s*(\\d+|[' + CN_CHARS + ']+)\\s*节)'
const SEC_TOKEN_RE = new RegExp(SEC_TOKEN, 'g')
// Plain appendix letter only (not A.2 subsections — those lack stable appendix ids).
const APP_TOKEN_RE = /附录\s*([A-Za-z])(?![A-Za-z.])/g
// One ref in a slash list may be §N, 第N节, or 附录 X / 附录 A.2
const LIST_REF_RE = new RegExp(
  '(?:§\\s*(\\d+(?:\\.\\d+)*|[' + CN_CHARS + ']+)|第\\s*(\\d+|[' + CN_CHARS + ']+)\\s*节|附录\\s*([A-Za-z])(\\.\\d+)?)',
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

/** Resolve a list-ref match to a heading id, or null if it should stay plain. */
function listRefToId(m: RegExpExecArray): string | null {
  if (m[3]) {
    // 附录 X or 附录 A.2 — subsection suffixes have no stable appendix id.
    if (m[4]) return null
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
export function linkifySectionRefs(html: string, docCode: string, knownIds: Set<string>, opts: LinkifyOptions = {}): string {
  if (!html || !docCode) return html

  const blocks: string[] = []
  const park = (s: string) => {
    const i = blocks.length
    blocks.push(s)
    return SLOT_OPEN + i + SLOT_CLOSE
  }
  let work = html.replace(/<(pre|code|h[1-6])\b[\s\S]*?<\/\1>/gi, (block) => park(block))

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
          out += title + park(lead0 + mkCross(targetCode, id, portalPhrase[0]))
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
            out += title + park(refMatch.lead + mkCross(targetCode, id, phrase))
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
        out += title + park(refMatch.lead + body)
        pos = m.index + title.length + refMatch.len
        BOOK_TITLE_RE.lastIndex = pos
        continue
      }


      out += title
      pos = m.index + title.length
    }
    out += work.slice(pos)
    work = out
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

  // ---- 4) Same-volume parallel「第X、Y节」「第X～Y节」 ----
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
    const id1 = sectionIdFromNumber(String(n1))
    const id2 = sectionIdFromNumber(String(n2))
    const p1 = knownIds.has(id1) ? mkSame(docCode, id1, a) : a
    const p2 = knownIds.has(id2) ? mkSame(docCode, id2, b) : b
    if (p1 === a && p2 === b) return full
    const sep = full.match(/[～~到至]/)?.[0] || '～'
    return park('第' + p1 + sep + p2 + '节')
  })

  // ---- 5) Same-volume individual refs ----
  work = work.replace(SEC_TOKEN_RE, (full, a, c) => {
    const id = tokenToSectionId(a, c)
    if (!id || !knownIds.has(id)) return full
    return mkSame(docCode, id, full)
  })
  work = work.replace(APP_TOKEN_RE, (full, letter) => {
    const id = appendixIdFromLetter(letter)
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
