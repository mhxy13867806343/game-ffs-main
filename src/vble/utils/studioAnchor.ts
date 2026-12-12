/**
 * Hash-router deep links in the docs look like:
 *   https://…/game-ffs-main/#/vble/celestial#void-castle-23boss-studio
 * The browser only has one location.hash, so the second "#studio-id" rides
 * inside it. Vue Router path matching must not treat that fragment as part of
 * the route path, and the page should scroll to the studio after mount.
 *
 * Documented gap: VOL.25 §8「工坊入口」— second #studio-id may not auto-scroll.
 */

const STUDIO_ID_RE = /^[A-Za-z][\w-]{1,120}$/

export function extractStudioAnchorFromHash(hash: string = typeof window !== 'undefined' ? window.location.hash : ''): string | null {
  if (!hash) return null
  // "#/vble/celestial#void-castle-23boss-studio" → ["", "/vble/celestial", "void-castle-23boss-studio"]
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

export function scrollToStudioAnchor(anchor: string | null = extractStudioAnchorFromHash(), attempts = 0): void {
  if (!anchor || typeof document === 'undefined') return
  const el = document.getElementById(anchor)
  if (el) {
    el.scrollIntoView({ behavior: 'smooth', block: 'start' })
    el.setAttribute('data-studio-scrolled', '1')
    return
  }
  if (attempts < 24) {
    window.setTimeout(() => scrollToStudioAnchor(anchor, attempts + 1), 80)
  }
}
