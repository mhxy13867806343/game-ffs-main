<template>
  <div class="lt-page">
    <!-- 顶部面包屑 -->
    <nav class="lt-breadcrumb" aria-label="页面位置导航">
      <router-link to="/vble" class="lt-crumb-link">首页</router-link>
      <span class="lt-crumb-sep" aria-hidden="true">/</span>
      <router-link to="/vble/modifier" class="lt-crumb-link">属性修改器</router-link>
      <span class="lt-crumb-sep" aria-hidden="true">/</span>
      <span class="lt-crumb-current">本地修改器源码与自行编译指南</span>
    </nav>

    <!-- 顶部英雄横幅 -->
    <header class="lt-hero">
      <div class="lt-hero-body">
        <div class="lt-badges">
          <span class="lt-badge lt-badge-amber">源码直供 · 本地自编译</span>
          <span class="lt-badge lt-badge-cyan">Windows / macOS 双平台</span>
          <span class="lt-badge lt-badge-green">支持一行命令自动下载并编译</span>
        </div>
        <h1 class="lt-title">本地修改器源码与自行编译指南</h1>
        <p class="lt-subtitle">
          官方同时提供两套可离线编译的本地修改器源码：纯 Python / PyQt5 的
          <strong>开发期数据工坊（dev_data_studio）</strong> 与 Go + Python 的
          <strong>独立属性控制器（attribute_controller）</strong>。支持直接下载源码压缩包，或复制下方一行命令自动完成下载、环境配置与可执行文件编译。
        </p>
      </div>
      <div class="lt-hero-actions">
        <router-link to="/vble/modifier" class="lt-btn lt-btn-secondary">
          返回网页修改器
        </router-link>
        <router-link to="/vble/download" class="lt-btn lt-btn-secondary">
          客户端下载大厅
        </router-link>
      </div>
    </header>

    <!-- 两套工具概览对比卡片 -->
    <section class="lt-overview-grid" aria-label="两套本地工具概览">
      <article class="lt-overview-card" :class="{ 'is-active': activeTool === 'dev_data_studio' }">
        <div class="lt-overview-head">
          <span class="lt-tag lt-tag-python">Python 3.10+ · PyQt5</span>
          <span class="lt-meta-size">源码包约 197 KB · 43 个文件</span>
        </div>
        <h2 class="lt-card-title">开发期数据工坊（dev_data_studio）</h2>
        <p class="lt-card-desc">
          纯 Python 桌面端全功能数据与属性工坊，内置数值配置、存档编辑、平衡沙盘、职业矩阵、SQLite 检查与 Excel 导入导出等模块，适合深度修改数据与开发调试。
        </p>
        <div class="lt-card-actions">
          <button
            type="button"
            class="lt-btn lt-btn-primary"
            @click="selectTool('dev_data_studio')"
          >
            {{ activeTool === 'dev_data_studio' ? '当前正在查看编译指南' : '查看编译指南' }}
          </button>
          <a
            :href="ddsZipUrl"
            download="dev-data-studio-src.zip"
            class="lt-btn lt-btn-outline"
          >
            下载源码 ZIP
          </a>
        </div>
      </article>

      <article class="lt-overview-card" :class="{ 'is-active': activeTool === 'attribute_controller' }">
        <div class="lt-overview-head">
          <span class="lt-tag lt-tag-go">Go 1.21+ · 内嵌 Web UI</span>
          <span class="lt-meta-size">源码包约 223 KB · 15 个文件</span>
        </div>
        <h2 class="lt-card-title">独立属性控制器（attribute_controller）</h2>
        <p class="lt-card-desc">
          轻量级零外部依赖 Go 单文件修改器，启动后通过本机浏览器控制台实时映射角色、怪物、装备、道具与魔法属性，无需注入或修改游戏本体文件。
        </p>
        <div class="lt-card-actions">
          <button
            type="button"
            class="lt-btn lt-btn-primary"
            @click="selectTool('attribute_controller')"
          >
            {{ activeTool === 'attribute_controller' ? '当前正在查看编译指南' : '查看编译指南' }}
          </button>
          <a
            :href="acZipUrl"
            download="attribute-controller-src.zip"
            class="lt-btn lt-btn-outline"
          >
            下载源码 ZIP
          </a>
        </div>
      </article>
    </section>

    <!-- 工具切换标签页 -->
    <div
      class="lt-tabs"
      role="tablist"
      aria-label="选择要查看编译说明的本地修改器工具"
      @keydown="onTabKeydown"
    >
      <button
        id="lt-tab-dev_data_studio"
        type="button"
        role="tab"
        class="lt-tab"
        :class="{ 'is-active': activeTool === 'dev_data_studio' }"
        :aria-selected="activeTool === 'dev_data_studio'"
        aria-controls="lt-panel-dev_data_studio"
        :tabindex="activeTool === 'dev_data_studio' ? 0 : -1"
        @click="activeTool = 'dev_data_studio'"
      >
        开发期数据工坊（dev_data_studio · Python）
      </button>
      <button
        id="lt-tab-attribute_controller"
        type="button"
        role="tab"
        class="lt-tab"
        :class="{ 'is-active': activeTool === 'attribute_controller' }"
        :aria-selected="activeTool === 'attribute_controller'"
        aria-controls="lt-panel-attribute_controller"
        :tabindex="activeTool === 'attribute_controller' ? 0 : -1"
        @click="activeTool = 'attribute_controller'"
      >
        独立属性控制器（attribute_controller · Go + Python）
      </button>
    </div>

    <!-- 面板 1：dev_data_studio -->
    <section
      v-if="activeTool === 'dev_data_studio'"
      id="lt-panel-dev_data_studio"
      role="tabpanel"
      aria-labelledby="lt-tab-dev_data_studio"
      class="lt-panel"
    >
      <div class="lt-section-box">
        <div class="lt-section-header">
          <div>
            <h2 class="lt-section-title">1. 工具简介、源码下载与环境前置要求</h2>
            <p class="lt-section-lead">
              适用场景：需要桌面 GUI 批量编辑英雄/怪物数值、存档 JSON、职业矩阵、掉落与平衡沙盘，并希望自行打包为独立 <code>.exe</code> 或 macOS <code>.app</code> 的玩家与开发者。
            </p>
          </div>
          <div class="lt-link-row">
            <a :href="ddsZipUrl" download="dev-data-studio-src.zip" class="lt-btn lt-btn-primary">
              下载 dev-data-studio-src.zip
            </a>
            <a
              href="https://github.com/mhxy13867806343/game-ffs-main/tree/main/tools/dev_data_studio"
              target="_blank"
              rel="noopener noreferrer"
              class="lt-btn lt-btn-outline"
            >
              GitHub 源码目录
            </a>
          </div>
        </div>

        <ul class="lt-req-list">
          <li><strong>Python 版本</strong>：Python 3.10 及以上（需包含 <code>pip</code> 与 <code>venv</code> 模块）。</li>
          <li><strong>第三方依赖</strong>：已内置 <code>requirements.txt</code>（包含 <code>PyQt5</code>、<code>openpyxl</code>、<code>Pillow</code>、<code>pyinstaller</code>）。</li>
          <li><strong>macOS 额外说明</strong>：内置 <code>build_mac.py</code> 会自动调用 PyInstaller、<code>codesign</code> 临时签名与 <code>hdiutil</code>，一次生成 <code>DevDataStudio.app</code> 与 <code>.dmg</code> 镜像。</li>
        </ul>
      </div>

      <div class="lt-section-box">
        <h2 class="lt-section-title">2. 一行命令直接下载并编译（推荐）</h2>
        <p class="lt-section-lead">
          无需安装 Git，复制到系统终端执行即可自动从官方 Pages 下载源码包、解压、创建独立虚拟环境、安装依赖并编译出可执行程序。
        </p>

        <div class="lt-cmd-card">
          <div class="lt-cmd-head">
            <span class="lt-cmd-label">Windows（PowerShell）一行下载并编译 .exe</span>
            <button
              type="button"
              class="lt-copy-btn"
              @click="copyCmd('dds-win-one', cmds.ddsWinOne)"
            >
              {{ copiedKey === 'dds-win-one' ? '已复制' : '一键复制' }}
            </button>
          </div>
          <pre class="lt-pre"><code>{{ cmds.ddsWinOne }}</code></pre>
        </div>

        <div class="lt-cmd-card">
          <div class="lt-cmd-head">
            <span class="lt-cmd-label">macOS（Terminal / zsh）一行下载并编译 .app / .dmg</span>
            <button
              type="button"
              class="lt-copy-btn"
              @click="copyCmd('dds-mac-one', cmds.ddsMacOne)"
            >
              {{ copiedKey === 'dds-mac-one' ? '已复制' : '一键复制' }}
            </button>
          </div>
          <pre class="lt-pre"><code>{{ cmds.ddsMacOne }}</code></pre>
        </div>
      </div>

      <div class="lt-section-box">
        <h2 class="lt-section-title">3. 分步自行编译命令（已手动下载源码包时）</h2>
        <p class="lt-section-lead">
          如果你已通过上方按钮下载并解压了 <code>dev-data-studio-src.zip</code>，进入解压后的 <code>dev_data_studio</code> 目录后按系统执行对应步骤：
        </p>

        <div class="lt-cmd-grid">
          <div class="lt-cmd-card">
            <div class="lt-cmd-head">
              <span class="lt-cmd-label">Windows（PowerShell）分步编译</span>
              <button
                type="button"
                class="lt-copy-btn"
                @click="copyCmd('dds-win-step', cmds.ddsWinStep)"
              >
                {{ copiedKey === 'dds-win-step' ? '已复制' : '一键复制' }}
              </button>
            </div>
            <pre class="lt-pre"><code>{{ cmds.ddsWinStep }}</code></pre>
          </div>

          <div class="lt-cmd-card">
            <div class="lt-cmd-head">
              <span class="lt-cmd-label">macOS（Terminal / zsh）分步编译</span>
              <button
                type="button"
                class="lt-copy-btn"
                @click="copyCmd('dds-mac-step', cmds.ddsMacStep)"
              >
                {{ copiedKey === 'dds-mac-step' ? '已复制' : '一键复制' }}
              </button>
            </div>
            <pre class="lt-pre"><code>{{ cmds.ddsMacStep }}</code></pre>
          </div>
        </div>
      </div>

      <div class="lt-section-box">
        <h2 class="lt-section-title">4. 运行说明与常见问题</h2>
        <ul class="lt-faq-list">
          <li><strong>直接源码启动（免打包）</strong>：安装依赖后执行 <code>python main.py</code>（Windows）或 <code>./run.sh</code>（macOS）即可直接打开窗口。</li>
          <li><strong>macOS 首次启动权限</strong>：由于自编译应用使用本地临时签名（ad-hoc），若系统提示无法验证开发者，可运行 <code>xattr -cr dist/DevDataStudio.app</code>，或在“系统设置 → 隐私与安全性”点击“仍要打开”。</li>
          <li><strong>Windows SmartScreen 提示</strong>：本地 PyInstaller 打包出的 <code>.exe</code> 无商业签名，若弹出 Windows 保护提示，点击“更多信息 → 仍要运行”即可。</li>
          <li><strong>pip 下载较慢</strong>：在 <code>pip install</code> 命令后追加 <code>-i https://pypi.tuna.tsinghua.edu.cn/simple</code> 可使用国内镜像加速。</li>
        </ul>
      </div>
    </section>

    <!-- 面板 2：attribute_controller -->
    <section
      v-else
      id="lt-panel-attribute_controller"
      role="tabpanel"
      aria-labelledby="lt-tab-attribute_controller"
      class="lt-panel"
    >
      <div class="lt-section-box">
        <div class="lt-section-header">
          <div>
            <h2 class="lt-section-title">1. 工具简介、源码下载与环境前置要求</h2>
            <p class="lt-section-lead">
              适用场景：希望在游玩过程中零侵入式实时调整队员属性、金币、怪物数值、装备与魔法参数，通过本机浏览器随时切换多套方案并可一键停用还原。
            </p>
          </div>
          <div class="lt-link-row">
            <a :href="acZipUrl" download="attribute-controller-src.zip" class="lt-btn lt-btn-primary">
              下载 attribute-controller-src.zip
            </a>
            <a
              href="https://github.com/mhxy13867806343/game-ffs-main/tree/main/tools/attribute_controller"
              target="_blank"
              rel="noopener noreferrer"
              class="lt-btn lt-btn-outline"
            >
              GitHub 源码目录
            </a>
          </div>
        </div>

        <ul class="lt-req-list">
          <li><strong>Go 环境</strong>：Go 1.21 及以上（<code>go.mod</code> 最低兼容 1.18，零第三方依赖，下载后无需拉取外部模块即可离线编译）。</li>
          <li><strong>自包含目录数据</strong>：源码包已内置完整的 <code>catalog.json</code> 与 <code>web/</code> 前端资源，编译时通过 <code>//go:embed</code> 自动打进单个可执行文件。</li>
          <li><strong>Python 3（可选）</strong>：仅当你在完整 Godot 游戏源码仓库中用 <code>catalog.py</code> / <code>build.py</code> 刷新最新游戏词条时才需要 Python 3；普通玩家直接 <code>go build</code> 无需 Python。</li>
        </ul>
      </div>

      <div class="lt-section-box">
        <h2 class="lt-section-title">2. 一行命令直接下载并编译（推荐）</h2>
        <p class="lt-section-lead">
          无需安装 Git，复制到系统终端执行即可自动下载源码包、解压并编译出独立可执行程序。
        </p>

        <div class="lt-cmd-card">
          <div class="lt-cmd-head">
            <span class="lt-cmd-label">Windows（PowerShell）一行下载并编译 AttributeController.exe</span>
            <button
              type="button"
              class="lt-copy-btn"
              @click="copyCmd('ac-win-one', cmds.acWinOne)"
            >
              {{ copiedKey === 'ac-win-one' ? '已复制' : '一键复制' }}
            </button>
          </div>
          <pre class="lt-pre"><code>{{ cmds.acWinOne }}</code></pre>
        </div>

        <div class="lt-cmd-card">
          <div class="lt-cmd-head">
            <span class="lt-cmd-label">macOS（Terminal / zsh）一行下载并编译 AttributeController</span>
            <button
              type="button"
              class="lt-copy-btn"
              @click="copyCmd('ac-mac-one', cmds.acMacOne)"
            >
              {{ copiedKey === 'ac-mac-one' ? '已复制' : '一键复制' }}
            </button>
          </div>
          <pre class="lt-pre"><code>{{ cmds.acMacOne }}</code></pre>
        </div>
      </div>

      <div class="lt-section-box">
        <h2 class="lt-section-title">3. 分步自行编译命令（含交叉编译）</h2>
        <p class="lt-section-lead">
          解压 <code>attribute-controller-src.zip</code> 并进入 <code>attribute_controller</code> 目录后执行：
        </p>

        <div class="lt-cmd-grid">
          <div class="lt-cmd-card">
            <div class="lt-cmd-head">
              <span class="lt-cmd-label">Windows（PowerShell）分步编译</span>
              <button
                type="button"
                class="lt-copy-btn"
                @click="copyCmd('ac-win-step', cmds.acWinStep)"
              >
                {{ copiedKey === 'ac-win-step' ? '已复制' : '一键复制' }}
              </button>
            </div>
            <pre class="lt-pre"><code>{{ cmds.acWinStep }}</code></pre>
          </div>

          <div class="lt-cmd-card">
            <div class="lt-cmd-head">
              <span class="lt-cmd-label">macOS（Terminal / zsh）分步编译</span>
              <button
                type="button"
                class="lt-copy-btn"
                @click="copyCmd('ac-mac-step', cmds.acMacStep)"
              >
                {{ copiedKey === 'ac-mac-step' ? '已复制' : '一键复制' }}
              </button>
            </div>
            <pre class="lt-pre"><code>{{ cmds.acMacStep }}</code></pre>
          </div>
        </div>
      </div>

      <div class="lt-section-box">
        <h2 class="lt-section-title">4. 运行参数与常见问题（必读）</h2>
        <ul class="lt-faq-list">
          <li>
            <strong>Windows 启动方式</strong>：双击 <code>AttributeController.exe</code> 会自动在默认浏览器打开控制台，默认读取 <code>%APPDATA%Godotapp_userdatagodot-2d-turn-based</code>。若自定义了游戏用户目录，可传入 <code>.AttributeController.exe -data "D:GamesMyGameData"</code>。
          </li>
          <li>
            <strong>macOS / Linux 启动方式（重要）</strong>：非 Windows 平台由 <code>platform_unix.go</code> 编译，不会自动探测默认路径或自动拉起浏览器，必须显式传入 <code>-data</code>（绝对路径）与 <code>-no-browser</code> 参数：
          </li>
        </ul>

        <div class="lt-cmd-card lt-cmd-inline">
          <div class="lt-cmd-head">
            <span class="lt-cmd-label">macOS 运行示例（复制终端输出的 http://127.0.0.1:... 地址到浏览器打开）</span>
            <button
              type="button"
              class="lt-copy-btn"
              @click="copyCmd('ac-mac-run', cmds.acMacRun)"
            >
              {{ copiedKey === 'ac-mac-run' ? '已复制' : '一键复制' }}
            </button>
          </div>
          <pre class="lt-pre"><code>{{ cmds.acMacRun }}</code></pre>
        </div>

        <ul class="lt-faq-list">
          <li><strong>安全与隔离边界</strong>：控制器仅绑定本机 <code>127.0.0.1</code> 随机端口与一次性令牌，不修改游戏本体，只读写 <code>user://attribute_controller</code> 下的配置文件；关闭页面后会自动停止并清理在线租约。</li>
          <li><strong>Windows SmartScreen / macOS 权限</strong>：本地编译的二进制文件如遇系统拦截，Windows 选择“更多信息 → 仍要运行”，macOS 执行 <code>chmod +x AttributeController</code> 即可运行。</li>
        </ul>
      </div>
    </section>

    <div class="sr-only" aria-live="polite">{{ copyStatusAnnouncement }}</div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

type ToolKey = 'dev_data_studio' | 'attribute_controller'

const activeTool = ref<ToolKey>('dev_data_studio')
const copiedKey = ref<string>('')
const copyStatusAnnouncement = ref<string>('')
let copyTimer: ReturnType<typeof setTimeout> | null = null

const baseUrl = import.meta.env.BASE_URL || '/'
const ddsZipUrl = `${baseUrl}downloads/dev-data-studio-src.zip`
const acZipUrl = `${baseUrl}downloads/attribute-controller-src.zip`

const PUBLIC_ORIGIN = 'https://mhxy13867806343.github.io/game-ffs-main/downloads'

const cmds = {
  ddsWinOne: [
    `$u="${PUBLIC_ORIGIN}/dev-data-studio-src.zip"`,
    '$d="$HOME\dev-data-studio-build"',
    'Remove-Item -Recurse -Force $d -ErrorAction SilentlyContinue',
    'New-Item -ItemType Directory -Force $d | Out-Null',
    'Invoke-WebRequest -Uri $u -OutFile "$d\src.zip"',
    'Expand-Archive -Force "$d\src.zip" -DestinationPath $d',
    'Set-Location "$d\dev_data_studio"',
    'python -m venv .venv',
    '.\.venv\Scripts\python.exe -m pip install -U pip -r requirements.txt',
    '.\.venv\Scripts\pyinstaller.exe --noconfirm --clean --windowed --onefile --name DevDataStudio --paths . --hidden-import PyQt5.sip --hidden-import openpyxl --hidden-import PIL.Image --hidden-import PIL.ImageDraw --hidden-import sqlite3 main.py',
    'Write-Host "编译完成: $d\dev_data_studio\dist\DevDataStudio.exe"'
  ].join('; '),

  ddsMacOne: [
    'd="$HOME/dev-data-studio-build"',
    'rm -rf "$d"',
    'mkdir -p "$d"',
    `curl -fsSL "${PUBLIC_ORIGIN}/dev-data-studio-src.zip" -o "$d/src.zip"`,
    'unzip -q "$d/src.zip" -d "$d"',
    'cd "$d/dev_data_studio"',
    'python3 -m venv .venv',
    './.venv/bin/python -m pip install -U pip -r requirements.txt',
    './.venv/bin/python build_mac.py',
    'echo "编译完成: $d/dev_data_studio/dist/DevDataStudio.app"'
  ].join(' && '),

  ddsWinStep: [
    '# 1. 进入解压后的源码目录',
    'cd dev_data_studio',
    '',
    '# 2. 创建并激活独立虚拟环境，安装依赖',
    'python -m venv .venv',
    '.\.venv\Scripts\python.exe -m pip install -U pip -r requirements.txt',
    '',
    '# 3. 使用 PyInstaller 编译为单文件 Windows .exe',
    '.\.venv\Scripts\pyinstaller.exe --noconfirm --clean --windowed --onefile ^',
    '  --name DevDataStudio --paths . ^',
    '  --hidden-import PyQt5.sip --hidden-import openpyxl ^',
    '  --hidden-import PIL.Image --hidden-import PIL.ImageDraw ^',
    '  --hidden-import sqlite3 main.py',
    '',
    '# 产物位于: dist\DevDataStudio.exe（如需免打包直接运行可执行: .\.venv\Scripts\python.exe main.py）'
  ].join('\n'),

  ddsMacStep: [
    '# 1. 进入解压后的源码目录',
    'cd dev_data_studio',
    '',
    '# 2. 创建独立虚拟环境并安装依赖',
    'python3 -m venv .venv',
    './.venv/bin/python -m pip install -U pip -r requirements.txt',
    '',
    '# 3. 方式 A：使用内置脚本一键构建 .app 与 .dmg（自动 ad-hoc 签名）',
    './.venv/bin/python build_mac.py',
    '# 产物位于: dist/DevDataStudio.app 与 dist/DevDataStudio-macOS-arm64.dmg',
    '',
    '# 3. 方式 B：或直接调用 PyInstaller 仅生成 .app',
    './.venv/bin/pyinstaller --noconfirm --clean --windowed --onedir \\',
    '  --name DevDataStudio --paths . \\',
    '  --hidden-import PyQt5.sip --hidden-import openpyxl \\',
    '  --hidden-import PIL.Image --hidden-import PIL.ImageDraw \\',
    '  --hidden-import sqlite3 main.py'
  ].join('\n'),

  acWinOne: [
    `$u="${PUBLIC_ORIGIN}/attribute-controller-src.zip"`,
    '$d="$HOME\attribute-controller-build"',
    'Remove-Item -Recurse -Force $d -ErrorAction SilentlyContinue',
    'New-Item -ItemType Directory -Force $d | Out-Null',
    'Invoke-WebRequest -Uri $u -OutFile "$d\src.zip"',
    'Expand-Archive -Force "$d\src.zip" -DestinationPath $d',
    'Set-Location "$d\attribute_controller"',
    '$env:GOOS="windows"',
    '$env:GOARCH="amd64"',
    'go build -trimpath -ldflags="-s -w -H=windowsgui" -o AttributeController.exe .',
    'Write-Host "编译完成: $d\attribute_controller\AttributeController.exe"'
  ].join('; '),

  acMacOne: [
    'd="$HOME/attribute-controller-build"',
    'rm -rf "$d"',
    'mkdir -p "$d"',
    `curl -fsSL "${PUBLIC_ORIGIN}/attribute-controller-src.zip" -o "$d/src.zip"`,
    'unzip -q "$d/src.zip" -d "$d"',
    'cd "$d/attribute_controller"',
    'go build -trimpath -ldflags="-s -w" -o AttributeController .',
    'chmod +x AttributeController',
    'echo "编译完成: $d/attribute_controller/AttributeController"'
  ].join(' && '),

  acWinStep: [
    '# 1. 进入解压后的源码目录',
    'cd attribute_controller',
    '',
    '# 2. 编译 Windows x64 无黑框可执行文件',
    '$env:GOOS="windows"; $env:GOARCH="amd64"',
    'go build -trimpath -ldflags="-s -w -H=windowsgui" -o AttributeController.exe .',
    '',
    '# 产物位于当前目录: .\AttributeController.exe（双击即启动浏览器控制台）'
  ].join('\n'),

  acMacStep: [
    '# 1. 进入解压后的源码目录',
    'cd attribute_controller',
    '',
    '# 2. 编译当前 macOS 本机架构可执行文件（Apple Silicon / Intel 自动适配）',
    'go build -trimpath -ldflags="-s -w" -o AttributeController .',
    'chmod +x AttributeController',
    '',
    '# 3. 可选：在 macOS 上交叉编译 Windows x64 版本',
    'GOOS=windows GOARCH=amd64 go build -trimpath -ldflags="-s -w -H=windowsgui" -o AttributeController.exe .'
  ].join('\n'),

  acMacRun: './AttributeController -data "$HOME/Library/Application Support/Godot/app_userdata/godot-2d-turn-based" -no-browser'
}

function selectTool(tool: ToolKey) {
  activeTool.value = tool
}

function onTabKeydown(e: KeyboardEvent) {
  const order: ToolKey[] = ['dev_data_studio', 'attribute_controller']
  const idx = order.indexOf(activeTool.value)
  if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
    e.preventDefault()
    const nextIdx = e.key === 'ArrowRight' ? (idx + 1) % order.length : (idx - 1 + order.length) % order.length
    const nextTool = order[nextIdx]
    activeTool.value = nextTool
    const el = document.getElementById(`lt-tab-${nextTool}`)
    el?.focus()
  }
}

async function copyCmd(key: string, text: string) {
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text)
    } else {
      const ta = document.createElement('textarea')
      ta.value = text
      ta.style.position = 'fixed'
      ta.style.opacity = '0'
      document.body.appendChild(ta)
      ta.select()
      document.execCommand('copy')
      document.body.removeChild(ta)
    }
    copiedKey.value = key
    copyStatusAnnouncement.value = '命令已复制到剪贴板'
    if (copyTimer) clearTimeout(copyTimer)
    copyTimer = setTimeout(() => {
      copiedKey.value = ''
      copyStatusAnnouncement.value = ''
    }, 2200)
  } catch {
    copyStatusAnnouncement.value = '复制失败，请手动选中代码块复制'
  }
}
</script>

<style scoped>
.lt-page {
  --lt-surface: #0f172a;
  --lt-surface-2: #162036;
  --lt-border: #334155;
  --lt-border-strong: #475569;
  --lt-text: #f8fafc;
  --lt-text-secondary: #cbd5e1;
  --lt-text-muted: #94a3b8;
  --lt-accent: #38bdf8;
  --lt-accent-bg: #0369a1;
  --lt-accent-bg-hover: #075985;
  --lt-accent-text: #ffffff;
  --lt-code-bg: #020617;
  --lt-code-text: #e2e8f0;
  --lt-code-head-bg: #1e293b;
  --lt-badge-amber-bg: #451a03;
  --lt-badge-amber-text: #fde68a;
  --lt-badge-amber-border: #b45309;
  --lt-badge-cyan-bg: #083344;
  --lt-badge-cyan-text: #a5f3fc;
  --lt-badge-cyan-border: #0e7490;
  --lt-badge-green-bg: #052e16;
  --lt-badge-green-text: #bbf7d0;
  --lt-badge-green-border: #15803d;
  --lt-inline-code-bg: #1e293b;
  --lt-inline-code-text: #7dd3fc;

  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  padding: 12px 12px 40px;
  box-sizing: border-box;
  color: var(--lt-text);
  overflow-x: clip;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

@media (prefers-color-scheme: light) {
  .lt-page {
    --lt-surface: #ffffff;
    --lt-surface-2: #f8fafc;
    --lt-border: #cbd5e1;
    --lt-border-strong: #94a3b8;
    --lt-text: #0f172a;
    --lt-text-secondary: #334155;
    --lt-text-muted: #475569;
    --lt-accent: #0369a1;
    --lt-accent-bg: #0369a1;
    --lt-accent-bg-hover: #075985;
    --lt-accent-text: #ffffff;
    --lt-code-bg: #0f172a;
    --lt-code-text: #f1f5f9;
    --lt-code-head-bg: #1e293b;
    --lt-badge-amber-bg: #fef3c7;
    --lt-badge-amber-text: #78350f;
    --lt-badge-amber-border: #d97706;
    --lt-badge-cyan-bg: #cffafe;
    --lt-badge-cyan-text: #164e63;
    --lt-badge-cyan-border: #0891b2;
    --lt-badge-green-bg: #dcfce7;
    --lt-badge-green-text: #14532d;
    --lt-badge-green-border: #16a34a;
    --lt-inline-code-bg: #e2e8f0;
    --lt-inline-code-text: #0f172a;
  }
}

.lt-breadcrumb {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  font-size: 0.85rem;
  color: var(--lt-text-muted);
}

.lt-crumb-link {
  color: var(--lt-accent);
  text-decoration: none;
  font-weight: 600;
}

.lt-crumb-link:hover {
  text-decoration: underline;
}

.lt-crumb-current {
  color: var(--lt-text);
  font-weight: 600;
}

.lt-hero {
  background: var(--lt-surface);
  border: 1px solid var(--lt-border);
  border-radius: 16px;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

@media (min-width: 900px) {
  .lt-hero {
    flex-direction: row;
    align-items: center;
    justify-content: space-between;
    padding: 26px 28px;
  }
}

.lt-hero-body {
  min-width: 0;
  flex: 1;
}

.lt-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 10px;
}

.lt-badge {
  display: inline-flex;
  align-items: center;
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 700;
  border: 1px solid transparent;
}

.lt-badge-amber {
  background: var(--lt-badge-amber-bg);
  color: var(--lt-badge-amber-text);
  border-color: var(--lt-badge-amber-border);
}

.lt-badge-cyan {
  background: var(--lt-badge-cyan-bg);
  color: var(--lt-badge-cyan-text);
  border-color: var(--lt-badge-cyan-border);
}

.lt-badge-green {
  background: var(--lt-badge-green-bg);
  color: var(--lt-badge-green-text);
  border-color: var(--lt-badge-green-border);
}

.lt-title {
  margin: 0;
  font-size: 1.55rem;
  line-height: 1.3;
  font-weight: 800;
  color: var(--lt-text);
}

@media (min-width: 640px) {
  .lt-title {
    font-size: 1.9rem;
  }
}

.lt-subtitle {
  margin: 10px 0 0;
  font-size: 0.94rem;
  line-height: 1.65;
  color: var(--lt-text-secondary);
}

.lt-hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  flex-shrink: 0;
}

.lt-overview-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
}

@media (min-width: 768px) {
  .lt-overview-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

.lt-overview-card {
  background: var(--lt-surface);
  border: 1px solid var(--lt-border);
  border-radius: 14px;
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  min-width: 0;
}

.lt-overview-card.is-active {
  border-color: var(--lt-accent);
  box-shadow: 0 0 0 1px var(--lt-accent);
}

.lt-overview-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.lt-tag {
  display: inline-flex;
  align-items: center;
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 700;
}

.lt-tag-python {
  background: var(--lt-badge-amber-bg);
  color: var(--lt-badge-amber-text);
  border: 1px solid var(--lt-badge-amber-border);
}

.lt-tag-go {
  background: var(--lt-badge-cyan-bg);
  color: var(--lt-badge-cyan-text);
  border: 1px solid var(--lt-badge-cyan-border);
}

.lt-meta-size {
  font-size: 0.8rem;
  color: var(--lt-text-muted);
  font-weight: 600;
}

.lt-card-title {
  margin: 0;
  font-size: 1.15rem;
  font-weight: 800;
  color: var(--lt-text);
}

.lt-card-desc {
  margin: 0;
  font-size: 0.9rem;
  line-height: 1.6;
  color: var(--lt-text-secondary);
  flex: 1;
}

.lt-card-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 4px;
}

.lt-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 9px 16px;
  border-radius: 10px;
  font-size: 0.88rem;
  font-weight: 700;
  line-height: 1.25;
  text-decoration: none;
  cursor: pointer;
  border: 1px solid transparent;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}

.lt-btn:focus-visible,
.lt-tab:focus-visible,
.lt-copy-btn:focus-visible,
.lt-crumb-link:focus-visible {
  outline: 2px solid var(--lt-accent);
  outline-offset: 2px;
}

.lt-btn-primary {
  background: var(--lt-accent-bg);
  color: var(--lt-accent-text);
}

.lt-btn-primary:hover {
  background: var(--lt-accent-bg-hover);
}

.lt-btn-secondary {
  background: var(--lt-surface-2);
  color: var(--lt-text);
  border-color: var(--lt-border-strong);
}

.lt-btn-secondary:hover {
  border-color: var(--lt-accent);
}

.lt-btn-outline {
  background: transparent;
  color: var(--lt-text);
  border-color: var(--lt-border-strong);
}

.lt-btn-outline:hover {
  border-color: var(--lt-accent);
  color: var(--lt-accent);
}

.lt-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  border-bottom: 1px solid var(--lt-border);
  padding-bottom: 12px;
}

.lt-tab {
  padding: 10px 16px;
  border-radius: 10px;
  border: 1px solid var(--lt-border);
  background: var(--lt-surface);
  color: var(--lt-text-secondary);
  font-size: 0.9rem;
  font-weight: 700;
  cursor: pointer;
  text-align: left;
}

.lt-tab.is-active {
  background: var(--lt-accent-bg);
  color: var(--lt-accent-text);
  border-color: var(--lt-accent-bg);
}

.lt-panel {
  display: flex;
  flex-direction: column;
  gap: 18px;
  min-width: 0;
}

.lt-section-box {
  background: var(--lt-surface);
  border: 1px solid var(--lt-border);
  border-radius: 14px;
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  min-width: 0;
}

.lt-section-header {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

@media (min-width: 900px) {
  .lt-section-header {
    flex-direction: row;
    align-items: flex-start;
    justify-content: space-between;
  }
}

.lt-section-title {
  margin: 0;
  font-size: 1.12rem;
  font-weight: 800;
  color: var(--lt-text);
}

.lt-section-lead {
  margin: 6px 0 0;
  font-size: 0.9rem;
  line-height: 1.6;
  color: var(--lt-text-secondary);
}

.lt-link-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  flex-shrink: 0;
}

.lt-req-list,
.lt-faq-list {
  margin: 0;
  padding-left: 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 0.9rem;
  line-height: 1.65;
  color: var(--lt-text-secondary);
}

.lt-page code:not(.lt-pre code) {
  background: var(--lt-inline-code-bg);
  color: var(--lt-inline-code-text);
  padding: 1px 6px;
  border-radius: 5px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.85em;
  word-break: break-word;
}

.lt-cmd-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 14px;
  min-width: 0;
}

@media (min-width: 960px) {
  .lt-cmd-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

.lt-cmd-card {
  border: 1px solid var(--lt-border-strong);
  border-radius: 12px;
  overflow: hidden;
  background: var(--lt-code-bg);
  min-width: 0;
  max-width: 100%;
}

.lt-cmd-inline {
  margin: 4px 0;
}

.lt-cmd-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding: 10px 14px;
  background: var(--lt-code-head-bg);
  border-bottom: 1px solid #334155;
}

.lt-cmd-label {
  font-size: 0.84rem;
  font-weight: 700;
  color: #f8fafc;
}

.lt-copy-btn {
  padding: 5px 12px;
  border-radius: 8px;
  border: 1px solid #38bdf8;
  background: #0369a1;
  color: #ffffff;
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
  flex-shrink: 0;
}

.lt-copy-btn:hover {
  background: #075985;
}

.lt-pre {
  margin: 0;
  padding: 14px;
  overflow-x: auto;
  max-width: 100%;
  box-sizing: border-box;
  background: var(--lt-code-bg);
  color: var(--lt-code-text);
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.82rem;
  line-height: 1.55;
  white-space: pre;
  -webkit-overflow-scrolling: touch;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
</style>
