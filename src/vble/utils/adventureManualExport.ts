import manual from '../data/adventureManual.json'
import { createStoreZip, type ZipEntry } from './storeZip'

interface ExportSection {
  id: string
  number: string
  title: string
  body: string
  tips: string[]
  controls?: string
  isKeys: boolean
}

export interface ManualDownload {
  name: string
  content: string | ArrayBuffer
  mime: string
}

function getSections(): ExportSection[] {
  const chapters: ExportSection[] = manual.chapters.map((chapter, index) => ({
    id: chapter.id,
    number: String(index + 1).padStart(2, '0'),
    title: chapter.title,
    body: chapter.body,
    tips: chapter.tips,
    isKeys: false
  }))
  chapters.push({
    id: 'keys',
    number: String(chapters.length + 1).padStart(2, '0'),
    title: manual.keys,
    body: manual.keys_note,
    tips: [],
    controls: manual.controls,
    isKeys: true
  })
  return chapters
}

function safeName(name: string): string {
  return Array.from(name, char => {
    const code = char.charCodeAt(0)
    return code < 32 || '/\\:*?"<>|'.includes(char) ? '_' : char
  }).join('')
}

function escapeHtml(text: string): string {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;')
}

function heading(section: ExportSection): string {
  return section.isKeys ? section.title : section.number + ' ' + section.title
}

function anchor(index: number): string {
  return 'manual-section-' + (index + 1)
}

function sectionMarkdown(section: ExportSection, level: number): string {
  const parts = ['#'.repeat(level) + ' ' + heading(section), section.body]
  if (section.tips.length) {
    parts.push(section.tips.map((tip, index) => (index + 1) + '. ' + tip).join('\n'))
  }
  if (section.controls !== undefined) {
    let fence = String.fromCharCode(96).repeat(3)
    while (section.controls.includes(fence)) fence += String.fromCharCode(96)
    parts.push(fence + 'text\n' + section.controls + '\n' + fence)
  }
  return parts.join('\n\n')
}

export function fullMarkdown(): string {
  const sections = getSections()
  const toc = sections.map((section, index) =>
    '- [' + heading(section) + '](#' + anchor(index) + ')'
  ).join('\n')
  return [
    '# ' + manual.title,
    manual.kicker,
    manual.intro,
    '## ' + manual.contents,
    toc,
    ...sections.map((section, index) =>
      '<a id="' + anchor(index) + '"></a>\n\n' + sectionMarkdown(section, 2)
    )
  ].join('\n\n') + '\n'
}

const offlineCss = [
  "*{box-sizing:border-box}",
  ":root{--bg:#0b1325;--surface:#14223b;--text:#e4ebf6;--muted:#c3d4e7;--heading:#ffe1a1;--accent:#8fe2e5;--border:#384961;color-scheme:dark}",
  "html{scroll-padding-top:1.6rem;scroll-behavior:smooth}",
  "body{margin:0;color:var(--text);background:var(--bg);font:17px/1.85 system-ui,'PingFang SC','Microsoft YaHei',sans-serif;overflow-wrap:anywhere}",
  "header{border-bottom:1px solid #56543f;background:radial-gradient(ellipse at 80% 120%,#254969,transparent 70%),#101c34}",
  "header>div,main{width:min(1110px,91%);margin:auto}",
  "header>div{padding:42px 0;position:relative}",
  "header p{margin:6px 0 0;color:var(--muted);max-width:78%}",
  "small,h1,h2,nav strong{color:var(--heading)}",
  "small{letter-spacing:.18em;font-weight:600}",
  "h1{font:700 clamp(2.15rem,5vw,3.2rem)/1.35 serif;letter-spacing:.12em;margin:.2em 0}",
  "header span{position:absolute;right:4%;top:50%;transform:translateY(-50%) rotate(12deg);display:grid;place-items:center;border:1px solid #e3cd9177;outline:1px dashed #e3cd9166;outline-offset:12px;border-radius:50%;width:128px;height:128px;font:108px/1 serif;color:var(--heading)}",
  "main{display:grid;grid-template-columns:246px minmax(0,1fr);gap:clamp(28px,5vw,72px);padding:40px 0 80px}",
  "main.single{display:block}",
  "a{color:var(--accent);text-decoration:none}",
  "a:hover,a:focus-visible{text-decoration:underline;text-underline-offset:5px}",
  "nav{position:sticky;top:22px;align-self:start;max-height:calc(100vh - 44px);overflow:auto;padding:0 10px 10px 0}",
  "nav strong{display:block;letter-spacing:.2em;margin-bottom:12px}",
  "nav a{display:block;padding:7px 6px;font-size:15px;line-height:1.5;color:var(--text);border-bottom:1px solid var(--border)}",
  "nav a:hover,nav a:focus-visible{color:var(--heading);background:var(--surface)}",
  "nav b{display:inline-block;min-width:36px}",
  "b,li::marker{color:var(--accent);font-weight:600;font-variant-numeric:tabular-nums}",
  "h2{font-size:1.5rem;line-height:1.5;margin:0 0 .65em}",
  "h2 b{font-size:1.1rem;margin-right:16px}",
  "section{padding-bottom:28px;margin-bottom:32px;border-bottom:1px solid var(--border)}",
  "section:last-child{margin-bottom:0;border-bottom:0}",
  "section:target h2{text-decoration:underline;text-decoration-color:var(--accent);text-underline-offset:7px}",
  "p{margin:0 0 1em}",
  "ol,pre{padding:18px 26px 18px 48px;background:var(--surface);border-left:3px solid #65bfc5;border-radius:0 10px 10px 0;margin:0 0 14px}",
  "li{padding-left:6px}li+li{margin-top:10px}",
  "section a{font-size:.86rem}",
  "pre{padding-left:24px;white-space:pre-wrap;font:inherit}",
  "@media(prefers-color-scheme:light){:root{--bg:#fff;--surface:#f1f5f9;--text:#1e293b;--muted:#475569;--heading:#854d0e;--accent:#0e7490;--border:#cbd5e1;color-scheme:light}header{background:linear-gradient(120deg,#fffbeb,#f0fdfa);border-color:#d6c49b}}",
  "@media(max-width:800px){main{display:block;padding-top:24px}nav{position:static;max-height:none;padding:0;margin-bottom:36px;columns:2;column-gap:16px}nav strong{column-span:all}nav a{break-inside:avoid}nav b{min-width:28px}header span{display:none}header p{max-width:none}header>div{padding:28px 0}}",
  "@media(max-width:480px){body{font-size:16px}nav{columns:1}ol{padding:16px 14px 16px 35px}h2{font-size:1.3rem}}",
  "@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}",
  "@media print{:root{--bg:#fff;--surface:#fff;--text:#111;--muted:#111;--heading:#111;--accent:#111;--border:#ccc;color-scheme:light}body{font-size:11pt}*{color:#111!important;background:none!important}header span,nav,section a{display:none}header>div,main{width:100%;display:block;padding:0}section{break-inside:avoid;margin:0;padding:14pt 0}header p{max-width:100%}}"
].join('\n')

function renderHtml(sections: ExportSection[], single = false): string {
  const title = single ? manual.title + ' - ' + heading(sections[0]) : manual.title
  const nav = single ? '' :
    '<nav id="contents"><strong>' + escapeHtml(manual.contents) + '</strong>' +
    sections.map((section, index) =>
      '<a href="#' + anchor(index) + '"><b>' + (section.isKeys ? '⌨' : section.number) + '</b>' +
      escapeHtml(section.title) + '</a>'
    ).join('') + '</nav>'
  const articles = sections.map((section, index) => {
    let html = '<section id="' + anchor(index) + '"><h2>' +
      (section.isKeys ? '' : '<b>' + section.number + '</b>') +
      escapeHtml(section.title) + '</h2><p>' + escapeHtml(section.body) + '</p>'
    if (section.tips.length) {
      html += '<ol>' + section.tips.map(tip => '<li>' + escapeHtml(tip) + '</li>').join('') + '</ol>'
    }
    if (section.controls !== undefined) html += '<pre>' + escapeHtml(section.controls) + '</pre>'
    if (!single) html += '<a href="#contents">' + escapeHtml(manual.back) + '</a>'
    return html + '</section>'
  }).join('\n')

  return '<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">' +
    '<meta name="viewport" content="width=device-width, initial-scale=1">' +
    '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">' +
    '<title>' + escapeHtml(title) + '</title><style>' + offlineCss + '</style></head><body>' +
    '<header id="top"><div><small>' + escapeHtml(manual.kicker) + '</small><h1>' +
    escapeHtml(manual.title) + '</h1><p>' + escapeHtml(manual.intro) +
    '</p><span aria-hidden="true">✧</span></div></header>' +
    '<main' + (single ? ' class="single"' : '') + '>' + nav +
    '<article>' + articles + '</article></main></body></html>\n'
}

export function fullHtml(): string {
  return renderHtml(getSections())
}

function chapterBaseName(section: ExportSection): string {
  return section.number + '-' + safeName(section.title)
}

function chapterMarkdown(section: ExportSection): string {
  return sectionMarkdown(section, 1) + '\n'
}

const htmlMime = 'text/html;charset=utf-8'
const markdownMime = 'text/markdown;charset=utf-8'

export function fullDownload(format: 'html' | 'md' | 'zip'): ManualDownload {
  const title = safeName(manual.title)
  if (format === 'html') {
    return { name: title + '-完整离线版.html', content: fullHtml(), mime: htmlMime }
  }
  if (format === 'md') {
    return { name: title + '-完整版.md', content: fullMarkdown(), mime: markdownMime }
  }
  const entries: ZipEntry[] = [
    { name: title + '-完整离线版.html', content: fullHtml() },
    { name: title + '-完整版.md', content: fullMarkdown() },
    ...getSections().map(section => ({
      name: 'chapters/' + chapterBaseName(section) + '.md',
      content: chapterMarkdown(section)
    }))
  ]
  return { name: title + '-全部文档.zip', content: createStoreZip(entries), mime: 'application/zip' }
}

export function chapterDownload(id: string, format: 'html' | 'md' = 'md'): ManualDownload {
  const section = getSections().find(item => item.id === id)
  if (!section) throw new Error('Unknown manual section: ' + id)
  return {
    name: chapterBaseName(section) + '.' + format,
    content: format === 'html' ? renderHtml([section], true) : chapterMarkdown(section),
    mime: format === 'html' ? htmlMime : markdownMime
  }
}

export function saveManualDownload(file: ManualDownload): void {
  const blob = new Blob([file.content], { type: file.mime })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = file.name
  link.style.display = 'none'
  document.body.appendChild(link)
  try {
    link.click()
  } finally {
    link.remove()
    window.setTimeout(() => URL.revokeObjectURL(url), 1000)
  }
}
