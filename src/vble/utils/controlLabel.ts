import { nextTick, type Directive } from 'vue'

// Naive UI 将属性落在外层容器上；把名称传递给实际接收键盘焦点的滑块或下拉控件。
const applyLabel = (el: HTMLElement, label: string) => {
  if (!(el instanceof HTMLElement)) return
  const slider = el.querySelector<HTMLElement>('[role="slider"]')
  if (slider) {
    slider.setAttribute('aria-label', label)
    return
  }
  const selection = el.querySelector<HTMLElement>('.n-base-selection-label')
  if (selection) {
    const selected = selection.querySelector('.n-base-selection-input__content')?.textContent?.trim()
    selection.setAttribute('role', 'button')
    selection.setAttribute('aria-haspopup', 'listbox')
    selection.setAttribute('aria-label', selected ? label + '：' + selected : label)
  }
}

export const vControlLabel: Directive<HTMLElement, string> = {
  mounted(el, binding) {
    applyLabel(el, binding.value)
    void nextTick(() => applyLabel(el, binding.value))
  },
  updated(el, binding) {
    void nextTick(() => applyLabel(el, binding.value))
  }
}
