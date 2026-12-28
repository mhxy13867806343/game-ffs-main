<template>
  <div class="feedback-view max-w-6xl mx-auto space-y-8 px-3 sm:px-6 py-4 min-h-[calc(100vh-120px)]">
    <!-- 顶部面包屑与标题区 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-purple-950/60 border border-blue-500/30 shadow-[0_0_30px_rgba(59,130,246,0.15)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10">
        <div class="flex flex-wrap items-center gap-2 text-xs text-gray-400 mb-3">
          <router-link to="/vble" class="hover:text-cyan-400 transition-colors">首页</router-link>
          <span>/</span>
          <span class="text-cyan-400 font-medium">问题反馈</span>
        </div>
        <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
          <span class="shrink-0">💬</span>
          <span class="min-w-0">问题反馈</span>
        </h1>
        <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
          遇到问题或有改进建议，可以通过下面的反馈入口告诉我们。
        </p>
      </div>
    </div>

    <!-- 反馈入口列表（数组驱动，后续可在 feedbackChannels 中继续添加） -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <a
        v-for="channel in feedbackChannels"
        :key="channel.id"
        :href="channel.href"
        target="_blank"
        rel="noopener noreferrer"
        class="group block p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 hover:border-cyan-400/60 hover:shadow-[0_0_25px_rgba(0,243,255,0.18)] transition-all no-underline"
      >
        <div class="flex items-start gap-4">
          <div class="flex items-center justify-center w-12 h-12 rounded-xl bg-slate-800 border border-slate-700 text-cyan-300 shrink-0">
            <svg class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10" />
              <path d="M12 8v4" />
              <path d="M12 16h.01" />
            </svg>
          </div>
          <div class="flex-1 min-w-0">
            <div class="flex items-center gap-2">
              <h2 class="text-lg font-bold text-white group-hover:text-cyan-300 transition-colors">{{ channel.title }}</h2>
              <span class="px-2 py-0.5 rounded-full bg-cyan-500/15 text-cyan-300 text-[11px] border border-cyan-500/30">外部链接</span>
            </div>
            <p class="text-xs sm:text-sm text-gray-300 mt-1.5 leading-relaxed">{{ channel.description }}</p>
            <div class="mt-3 flex items-center gap-1.5 text-xs text-cyan-400 font-mono break-all">
              <span>{{ channel.href }}</span>
              <svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6" />
                <polyline points="15 3 21 3 21 9" />
                <line x1="10" y1="14" x2="21" y2="3" />
              </svg>
            </div>
          </div>
        </div>
      </a>
    </div>

    <section class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-3">
      <h2 class="text-lg font-bold text-white flex items-center gap-2">
        <span>💬</span> 站内评论
      </h2>
      <p class="text-xs sm:text-sm text-gray-400 leading-relaxed">
        用 GitHub 账号登录后即可在这里留言。评论会保存到本仓库的 Discussions。
      </p>
      <div ref="giscusHost" class="giscus-host min-h-[120px]"></div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue"
import '@/vble/styles/core-interactions.css'

const giscusHost = ref<HTMLElement | null>(null)

onMounted(() => {
  const host = giscusHost.value
  if (!host || host.querySelector("script[src=\"https://giscus.app/client.js\"]")) return
  const script = document.createElement("script")
  script.src = "https://giscus.app/client.js"
  script.async = true
  script.crossOrigin = "anonymous"
  script.setAttribute("data-repo", "mhxy13867806343/game-ffs-main")
  script.setAttribute("data-repo-id", "R_kgDOVYsKvg")
  script.setAttribute("data-category", "Announcements")
  script.setAttribute("data-category-id", "DIC_kwDOVYsKvs4DNHws")
  script.setAttribute("data-mapping", "specific")
  script.setAttribute("data-term", "vble-feedback")
  script.setAttribute("data-strict", "1")
  script.setAttribute("data-reactions-enabled", "1")
  script.setAttribute("data-emit-metadata", "0")
  script.setAttribute("data-input-position", "bottom")
  script.setAttribute("data-theme", "preferred_color_scheme")
  script.setAttribute("data-lang", "zh-CN")
  script.setAttribute("data-loading", "lazy")
  host.appendChild(script)
})
interface FeedbackChannel {
  id: string
  title: string
  description: string
  href: string
}

// 反馈入口列表：目前只有 GitHub Issues 一个真实渠道，新渠道在此追加即可
const feedbackChannels: FeedbackChannel[] = [
  {
    id: 'github-issues',
    title: 'GitHub Issues 反馈',
    description: '前往本项目的 GitHub Issues 页面提交问题或建议。',
    href: 'https://github.com/mhxy13867806343/game-ffs-main/issues'
  }
]
</script>
