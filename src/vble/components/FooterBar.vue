<template>
  <footer class="vble-footer bg-[#080c16]/95 border-t border-white/8 py-4.5 px-4 mt-10 text-[0.85rem] text-gray-500">
    <div class="max-w-7xl mx-auto flex flex-col md:flex-row md:flex-wrap items-center md:justify-between gap-3">
      <div class="vble-footer-brand text-center md:text-left leading-relaxed text-xs">
        <div class="vble-footer-title text-amber-400 font-medium leading-snug">罪终幻想之太阳的毁灭</div>
        <div lang="en" class="vble-footer-subtitle text-[10px] text-cyan-400 tracking-wider leading-snug">ECLIPSE OF THE SUN</div>
        <div class="vble-footer-copy mt-1">2026 Next-Gen JRPG Official Game Portal</div>
      </div>

      <!-- 社交一键分享组件 -->
      <div class="vble-footer-share" role="group" aria-label="分享当前页面">
        <SocialShareBar mode="inline" :show-label="false" />
      </div>

      <nav aria-label="页脚快捷导航" class="vble-footer-nav flex flex-wrap justify-center gap-x-4 gap-y-2 text-xs">
        <router-link
          v-for="link in footerQuickLinks"
          :key="link.path"
          :to="link.path"
          class="vble-footer-link text-gray-400 no-underline transition-colors hover:text-cyan-400"
          :aria-current="route.path.replace(/\/+$/, '') === link.path ? 'page' : undefined"
        >
          {{ link.name }}
        </router-link>
      </nav>
    </div>
  </footer>
</template>

<script setup lang="ts">
import { footerQuickLinks } from '../config/navigation'
import SocialShareBar from '@/components/SocialShareBar.vue'

const route = useRoute()
</script>

<style scoped>
.vble-footer {
  box-sizing: border-box;
  max-width: 100%;
}

.vble-footer-brand,
.vble-footer-share {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}

.vble-footer-nav {
  width: 100%;
  min-width: 0;
}

.vble-footer-copy {
  color: #cbd5e1 !important;
}

.vble-footer .vble-footer-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 28px;
  max-width: 100%;
  padding: 2px 4px;
  border-radius: 4px;
  text-align: center;
  overflow-wrap: anywhere;
  color: #cbd5e1 !important;
}

.vble-footer .vble-footer-link:hover {
  color: #67e8f9 !important;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.vble-footer .vble-footer-link[aria-current="page"] {
  color: #67e8f9 !important;
  font-weight: 700;
  text-decoration: underline;
  text-underline-offset: 4px;
}

.vble-footer :deep(a:focus-visible),
.vble-footer :deep(button:focus-visible),
.vble-footer .vble-footer-link:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}

@media (max-width: 767px) {
  .vble-footer-share {
    width: 100%;
  }

  .vble-footer-share :deep(.social-share-inline),
  .vble-footer-share :deep(.social-share) {
    justify-content: center;
  }
}

@media (min-width: 768px) {
  .vble-footer-brand {
    flex: 0 1 auto;
  }

  .vble-footer-nav {
    justify-content: flex-start;
    padding-top: 8px;
    border-top: 1px solid rgba(148, 163, 184, 0.3);
  }
}

/* 页脚与主内容保持一致，避让右侧固定快捷栏 */
@media (min-width: 768px) and (max-width: 1503px) {
  .vble-footer {
    padding-right: 76px;
  }
}

@media (prefers-color-scheme: light) {
  .vble-footer {
    border-color: #cbd5e1;
  }

  .vble-footer .vble-footer-copy {
    color: #475569 !important;
  }

  .vble-footer .vble-footer-title {
    color: #92400e !important;
  }

  .vble-footer .vble-footer-subtitle {
    color: #155e75 !important;
  }

  .vble-footer .vble-footer-link {
    color: #334155 !important;
  }

  .vble-footer .vble-footer-link:hover,
  .vble-footer .vble-footer-link[aria-current="page"] {
    color: #155e75 !important;
  }

  .vble-footer :deep(a:focus-visible),
  .vble-footer :deep(button:focus-visible),
  .vble-footer .vble-footer-link:focus-visible {
    outline-color: #0369a1;
  }
}

@media (prefers-reduced-motion: reduce) {
  .vble-footer-link {
    transition: none;
  }
}
</style>
