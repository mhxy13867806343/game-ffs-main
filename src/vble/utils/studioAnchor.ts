/**
 * Hash-router deep links in the docs look like:
 *   https://…/game-ffs-main/#/vble/celestial#void-castle-23boss-studio
 * The browser only has one location.hash, so the second "#studio-id" rides
 * inside it. Vue Router path matching must not treat that fragment as part of
 * the route path, and the page should scroll to the studio after mount.
 *
 * Documented gap: VOL.25 §8「工坊入口」— second #studio-id may not auto-scroll.
 *
 * Shared multi-tab studios also expose volume-specific alias ids (e.g.
 * vol12-rps-contract-studio) so each volume's 入口 can select the right tab
 * before scrolling to the shared panel.
 */

const STUDIO_ID_RE = /^[A-Za-z][\w-]{1,120}$/

/** Alias studio ids → always-mounted panel id used for scrolling. */
export const STUDIO_SCROLL_ALIASES: Record<string, string> = {
  'vol12-rps-contract-studio': 'vol11-vol12-contract-studio',
  'vol23-reef-contract-studio': 'vol02-vol23-dungeon-contract-studio',
  'vol10-wuxing-contract-studio': 'vol01-10-24-story-contract-studio',
  'vol13-sanctuary-contract-studio': 'vol13-15-teaching-contract-studio',
  'vol14-mysidia-contract-studio': 'vol13-15-teaching-contract-studio',
  'vol04-hero-growth-studio': 'vol01-vol04-hero-contract-studio',
  'vol20-npc-ledger-studio': 'sky-city-npc-studio',
  'vol21-sky-city-studio': 'sky-city-npc-studio',
  'vol25-ledger-studio': 'vol08-vol25-contract-studio',
}

export const STUDIO_TAB_EVENT = 'vble-studio-tab'

export function extractStudioAnchorFromHash(hash: string = typeof window !== 'undefined' ? window.location.hash : ''): string | null {
  if (!hash) return null
  const parts = hash.split('#')
  if (parts.length < 3) return null
  const raw = (parts[parts.length - 1] || '').split(/[?&]/)[0].trim()
  if (!raw || !STUDIO_ID_RE.test(raw)) return null
  return raw
}

/** Strip a trailing "#studio-id" that leaked into a path string. */
export function stripStudioAnchorFromPath(path: string): { path: string; anchor: string | null } {
  const idx = path.indexOf('#')
  if (idx === -1) return { path, anchor: null }
  const anchor = path.slice(idx + 1).split(/[?&]/)[0].trim()
  const clean = path.slice(0, idx)
  if (!anchor || !STUDIO_ID_RE.test(anchor)) return { path: clean || '/', anchor: null }
  return { path: clean || '/', anchor }
}

const STUDIO_SCROLL_MARGIN_PX = 96

function ensureStudioScrollMargin(el: HTMLElement): void {
  const currentMargin = parseFloat(getComputedStyle(el).scrollMarginTop || '0') || 0
  if (currentMargin >= STUDIO_SCROLL_MARGIN_PX - 1) return
  el.style.scrollMarginTop = STUDIO_SCROLL_MARGIN_PX + 'px'
}

function realignStudioAnchor(anchor: string, token: number, rounds = 0): void {
  window.setTimeout(() => {
    if (token !== studioScrollToken) return
    if (extractStudioAnchorFromHash() !== anchor) return
    const scrollId = STUDIO_SCROLL_ALIASES[anchor] || anchor
    const el = document.getElementById(scrollId)
    if (!el) return
    ensureStudioScrollMargin(el)
    const top = el.getBoundingClientRect().top
    const margin = parseFloat(getComputedStyle(el).scrollMarginTop || '0') || 0
    if (Math.abs(top - margin) > 4) el.scrollIntoView({ behavior: 'auto', block: 'start' })
    if (rounds < 2) realignStudioAnchor(anchor, token, rounds + 1)
  }, rounds === 0 ? 600 : 400)
}

let studioScrollToken = 0

function notifyStudioTab(anchor: string): void {
  if (typeof window === 'undefined') return
  window.dispatchEvent(new CustomEvent(STUDIO_TAB_EVENT, { detail: { anchor } }))
}

export function scrollToStudioAnchor(anchor: string | null = extractStudioAnchorFromHash(), attempts = 0): void {
  if (!anchor || typeof document === 'undefined') return
  notifyStudioTab(anchor)
  const scrollId = STUDIO_SCROLL_ALIASES[anchor] || anchor
  const el = document.getElementById(scrollId)
  if (el) {
    ensureStudioScrollMargin(el)
    el.scrollIntoView({ behavior: 'smooth', block: 'start' })
    el.setAttribute('data-studio-scrolled', '1')
    const token = ++studioScrollToken
    realignStudioAnchor(anchor, token)
    return
  }
  if (attempts < 80) {
    window.setTimeout(() => scrollToStudioAnchor(anchor, attempts + 1), 80)
  }
}
