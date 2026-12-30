import { nextTick, type Directive } from 'vue'

// Naive UI 默认将 id/name 落在外层容器；转移到实际接收操作的内部控件。
interface ControlState {
  id: string
  name: string
  observer?: MutationObserver
}
const states = new WeakMap<HTMLElement, ControlState>()

const identify = (el: Element, id: string, name = id) => {
  if (el.getAttribute('id') !== id) el.setAttribute('id', id)
  if (el.getAttribute('name') !== name) el.setAttribute('name', name)
}

const apply = (el: HTMLElement) => {
  const state = states.get(el)
  if (!state) return
  if (el.id) {
    state.id = el.id
    el.removeAttribute('id')
  }
  const outerName = el.getAttribute('name')
  if (outerName) {
    state.name = outerName
    el.removeAttribute('name')
  }
  const { id, name } = state
  if (!id || !name) return

  if (el.classList.contains('n-radio-group')) {
    el.querySelectorAll<HTMLInputElement>('input[type="radio"]').forEach((input, index) => {
      const suffix = input.value ? input.value.replace(/_/g, '-') : String(index + 1)
      identify(input, id + '-' + suffix, name)
    })
    return
  }
  if (el.classList.contains('n-pagination')) {
    el.querySelectorAll('input, select, textarea').forEach((input, index) => {
      const suffix = input.closest('.n-pagination-quick-jumper') ? 'page-jumper' : 'input-' + (index + 1)
      identify(input, id + '-' + suffix, name + '-' + suffix)
    })
    el.querySelectorAll('.n-select .n-base-selection-label').forEach((selection) => {
      identify(selection, id + '-page-size', name + '-page-size')
    })
    return
  }
  const target = el.querySelector('input, select, textarea, [role="slider"], .n-base-selection-label')
  identify(target || el, id, name)
}

export const vControlId: Directive<HTMLElement, string | undefined> = {
  mounted(el, binding) {
    if (!(el instanceof HTMLElement)) return
    // 单选组会将 name 作为组件属性直接传给内部输入框。
    const fallback = binding.value || el.id || el.getAttribute('name') || ''
    const state: ControlState = { id: el.id || fallback, name: el.getAttribute('name') || fallback }
    states.set(el, state)
    apply(el)
    void nextTick(() => apply(el))
    if (el.classList.contains('n-pagination') || el.classList.contains('n-select') || el.classList.contains('n-radio-group')) {
      state.observer = new MutationObserver(() => apply(el))
      state.observer.observe(el, { childList: true, subtree: true })
    }
  },
  updated(el) {
    apply(el)
  },
  beforeUnmount(el) {
    states.get(el)?.observer?.disconnect()
    states.delete(el)
  }
}
