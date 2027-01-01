/**
 * 本地修改器工具数据驱动配置。
 * 新增工具或发布新版本（v1.1.0 / v1.2.0 ...）时，只需在 localTools 中追加数据与截图，
 * 列表页 /vble/local-tools、详情页 /vble/local-tools/:slug 与版本历史弹窗会自动渲染。
 */

export interface LocalToolScreenshot {
  /** public/images/local-tools/ 下的文件名 */
  file: string
  title: string
  desc: string
  width: number
  height: number
}

export interface LocalToolVersion {
  version: string
  /** YYYY-MM-DD */
  releasedAt: string
  title: string
  highlights: string[]
  /** 该版本关联的截图文件名（对应 screenshots[].file） */
  screenshots: string[]
}

export interface LocalToolCommand {
  id: string
  label: string
  code: string
}

export interface LocalToolFaq {
  q: string
  a: string
  command?: LocalToolCommand
}

export interface LocalTool {
  slug: string
  name: string
  dirName: string
  stackTags: string[]
  stackTone: 'python' | 'go'
  packageMeta: string
  summary: string
  scenario: string
  zipFile: string
  githubUrl: string
  latestVersion: string
  updatedAt: string
  requirements: string[]
  screenshots: LocalToolScreenshot[]
  oneLine: { windows: LocalToolCommand; mac: LocalToolCommand }
  steps: { windows: LocalToolCommand; mac: LocalToolCommand }
  stepIntro: string
  faqTitle: string
  faqs: LocalToolFaq[]
  versions: LocalToolVersion[]
}

export const LOCAL_TOOLS_DOWNLOAD_ORIGIN = 'https://mhxy13867806343.github.io/game-ffs-main/downloads'

const DDS_ZIP = `${LOCAL_TOOLS_DOWNLOAD_ORIGIN}/dev-data-studio-src.zip`
const AC_ZIP = `${LOCAL_TOOLS_DOWNLOAD_ORIGIN}/attribute-controller-src.zip`

export const localTools: LocalTool[] = [
  {
    slug: 'dev-data-studio',
    name: '开发期数据工坊（dev_data_studio）',
    dirName: 'dev_data_studio',
    stackTags: ['Python 3.10+', 'PyQt5', 'PyInstaller'],
    stackTone: 'python',
    packageMeta: '源码包约 197 KB · 43 个文件',
    summary:
      '纯 Python 桌面端全功能数据与属性工坊，内置数值配置、存档编辑、平衡沙盘、职业矩阵、SQLite 检查与 Excel 导入导出等模块，适合深度修改数据与开发调试。',
    scenario:
      '需要桌面 GUI 批量编辑英雄/怪物数值、存档 JSON、职业矩阵、掉落与平衡沙盘，并希望自行打包为独立 .exe 或 macOS .app 的玩家与开发者。',
    zipFile: 'dev-data-studio-src.zip',
    githubUrl: 'https://github.com/mhxy13867806343/game-ffs-main/tree/main/tools/dev_data_studio',
    latestVersion: 'v1.0.0',
    updatedAt: '2027-01-01',
    requirements: [
      'Python 版本：Python 3.10 及以上（需包含 pip 与 venv 模块）。',
      '第三方依赖：已内置 requirements.txt（包含 PyQt5、openpyxl、Pillow、pyinstaller）。',
      'macOS 额外说明：内置 build_mac.py 会自动调用 PyInstaller、codesign 临时签名与 hdiutil，一次生成 DevDataStudio.app 与 .dmg 镜像。'
    ],
    screenshots: [
      {
        file: 'dev-data-studio-01-equipment.webp',
        title: '装备数据总览与表单编辑',
        desc: '左侧分类与文件导航、中间装备表格、右侧表对象结构与属性表单，底部为联动计算公式编辑区。',
        width: 1726,
        height: 900
      },
      {
        file: 'dev-data-studio-02-monsters.webp',
        title: '怪物数据总览与贴图预览',
        desc: 'monsters/normal_monsters.json 共 122 条怪物记录，右侧展示怪物贴图、基础属性与状态计算公式。',
        width: 1726,
        height: 900
      },
      {
        file: 'dev-data-studio-03-story.webp',
        title: '主线剧情编辑器视图',
        desc: '按章节、幕与剧情节点逐级浏览 story.json，右侧可编辑节点标题、剧情描述与节点完整 JSON。',
        width: 1726,
        height: 900
      },
      {
        file: 'dev-data-studio-04-job-matrix.webp',
        title: '职业矩阵与六维雷达对比',
        desc: '职业成长、习得魔法与六维雷达对比总览，可勾选多个职业并排比较成长速度与属性倾向。',
        width: 1726,
        height: 900
      }
    ],
    oneLine: {
      windows: {
        id: 'dds-win-one',
        label: 'Windows（PowerShell）一行下载并编译 .exe',
        code: [
          `$u="${DDS_ZIP}"`,
          String.raw`$d="$HOME\dev-data-studio-build"`,
          'Remove-Item -Recurse -Force $d -ErrorAction SilentlyContinue',
          'New-Item -ItemType Directory -Force $d | Out-Null',
          String.raw`Invoke-WebRequest -Uri $u -OutFile "$d\src.zip"`,
          String.raw`Expand-Archive -Force "$d\src.zip" -DestinationPath $d`,
          String.raw`Set-Location "$d\dev_data_studio"`,
          'python -m venv .venv',
          String.raw`.\.venv\Scripts\python.exe -m pip install -U pip -r requirements.txt`,
          String.raw`.\.venv\Scripts\pyinstaller.exe --noconfirm --clean --windowed --onefile --name DevDataStudio --paths . --hidden-import PyQt5.sip --hidden-import openpyxl --hidden-import PIL.Image --hidden-import PIL.ImageDraw --hidden-import sqlite3 main.py`,
          String.raw`Write-Host "编译完成: $d\dev_data_studio\dist\DevDataStudio.exe"`
        ].join('; ')
      },
      mac: {
        id: 'dds-mac-one',
        label: 'macOS（Terminal / zsh）一行下载并编译 .app / .dmg',
        code: [
          'd="$HOME/dev-data-studio-build"',
          'rm -rf "$d"',
          'mkdir -p "$d"',
          `curl -fsSL "${DDS_ZIP}" -o "$d/src.zip"`,
          'unzip -q "$d/src.zip" -d "$d"',
          'cd "$d/dev_data_studio"',
          'python3 -m venv .venv',
          './.venv/bin/python -m pip install -U pip -r requirements.txt',
          './.venv/bin/python build_mac.py',
          'echo "编译完成: $d/dev_data_studio/dist/DevDataStudio.app"'
        ].join(' && ')
      }
    },
    steps: {
      windows: {
        id: 'dds-win-step',
        label: 'Windows（PowerShell）分步编译',
        code: [
          '# 1. 进入解压后的源码目录',
          'cd dev_data_studio',
          '',
          '# 2. 创建并激活独立虚拟环境，安装依赖',
          'python -m venv .venv',
          String.raw`.\.venv\Scripts\python.exe -m pip install -U pip -r requirements.txt`,
          '',
          '# 3. 使用 PyInstaller 编译为单文件 Windows .exe',
          String.raw`.\.venv\Scripts\pyinstaller.exe --noconfirm --clean --windowed --onefile \``,
          '  --name DevDataStudio --paths . `',
          '  --hidden-import PyQt5.sip --hidden-import openpyxl `',
          '  --hidden-import PIL.Image --hidden-import PIL.ImageDraw `',
          '  --hidden-import sqlite3 main.py',
          '',
          String.raw`# 产物位于: dist\DevDataStudio.exe（如需免打包直接运行可执行: .\.venv\Scripts\python.exe main.py）`
        ].join('\n')
      },
      mac: {
        id: 'dds-mac-step',
        label: 'macOS（Terminal / zsh）分步编译',
        code: [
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
        ].join('\n')
      }
    },
    stepIntro: '如果你已通过上方按钮下载并解压了 dev-data-studio-src.zip，进入解压后的 dev_data_studio 目录后按系统执行对应步骤：',
    faqTitle: '运行说明与常见问题',
    faqs: [
      { q: '直接源码启动（免打包）', a: '安装依赖后执行 python main.py（Windows）或 ./run.sh（macOS）即可直接打开窗口。' },
      {
        q: 'macOS 首次启动权限',
        a: '由于自编译应用使用本地临时签名（ad-hoc），若系统提示无法验证开发者，可运行 xattr -cr dist/DevDataStudio.app，或在“系统设置 → 隐私与安全性”点击“仍要打开”。'
      },
      {
        q: 'Windows SmartScreen 提示',
        a: '本地 PyInstaller 打包出的 .exe 无商业签名，若弹出 Windows 保护提示，点击“更多信息 → 仍要运行”即可。'
      },
      { q: 'pip 下载较慢', a: '在 pip install 命令后追加 -i https://pypi.tuna.tsinghua.edu.cn/simple 可使用国内镜像加速。' }
    ],
    versions: [
      {
        version: 'v1.0.0',
        releasedAt: '2027-01-01',
        title: '首次公开发布源码与自行编译指南',
        highlights: [
          '公开完整 Python / PyQt5 源码，并提供官方源码 ZIP 下载。',
          '补齐 requirements.txt（PyQt5、openpyxl、Pillow、pyinstaller），支持 Windows 与 macOS 自行编译。',
          '构建脚本改为通用 Python 解释器路径，移除个人本机路径依赖。',
          '提供装备、怪物、主线剧情、职业矩阵四张实机界面总览截图。'
        ],
        screenshots: [
          'dev-data-studio-01-equipment.webp',
          'dev-data-studio-02-monsters.webp',
          'dev-data-studio-03-story.webp',
          'dev-data-studio-04-job-matrix.webp'
        ]
      }
    ]
  },
  {
    slug: 'attribute-controller',
    name: '独立属性控制器（attribute_controller）',
    dirName: 'attribute_controller',
    stackTags: ['Go 1.21+', '内嵌 Web UI', 'Python 3（可选）'],
    stackTone: 'go',
    packageMeta: '源码包约 223 KB · 15 个文件',
    summary:
      '轻量级零外部依赖 Go 单文件修改器，启动后通过本机浏览器控制台实时映射角色、怪物、装备、道具与魔法属性，无需注入或修改游戏本体文件。',
    scenario:
      '希望在游玩过程中零侵入式实时调整队员属性、金币、怪物数值、装备与魔法参数，通过本机浏览器随时切换多套方案并可一键停用还原。',
    zipFile: 'attribute-controller-src.zip',
    githubUrl: 'https://github.com/mhxy13867806343/game-ffs-main/tree/main/tools/attribute_controller',
    latestVersion: 'v1.0.0',
    updatedAt: '2027-01-01',
    requirements: [
      'Go 环境：Go 1.21 及以上（go.mod 最低兼容 1.18，零第三方依赖，下载后无需拉取外部模块即可离线编译）。',
      '自包含目录数据：源码包已内置完整的 catalog.json 与 web/ 前端资源，编译时通过 //go:embed 自动打进单个可执行文件。',
      'Python 3（可选）：仅当你在完整 Godot 游戏源码仓库中用 catalog.py / build.py 刷新最新游戏词条时才需要 Python 3；普通玩家直接 go build 无需 Python。'
    ],
    screenshots: [
      {
        file: 'attribute-controller-01-characters.webp',
        title: '主控制台与角色属性配置总览',
        desc: '「日常」配置标签下为纳哈特设置当前 HP 575、当前 MP 120、物攻 711，左侧设置组同步显示修改摘要。',
        width: 1440,
        height: 1063
      },
      {
        file: 'attribute-controller-02-monsters.webp',
        title: '怪物分类筛选与属性编辑视图',
        desc: '切换到「单人」标签并选择怪物分类（共 8508 项，支持分页与搜索），可调整出战 HP、物攻、奖励经验等。',
        width: 1440,
        height: 1073
      },
      {
        file: 'attribute-controller-03-equipment.webp',
        title: '装备分类与「全队」配置标签',
        desc: '「全队」标签下编辑装备「狙击者」，可修改售价、买价、物攻、魔攻等字段，留空即沿用游戏原值。',
        width: 1440,
        height: 960
      },
      {
        file: 'attribute-controller-04-items.webp',
        title: '道具分类与「指定多个」模式',
        desc: '「自选」标签下以「指定多个」模式选择道具「恢复药」，可统一调整背包数量、买价、卖价与 HP 回复量。',
        width: 1440,
        height: 960
      }
    ],
    oneLine: {
      windows: {
        id: 'ac-win-one',
        label: 'Windows（PowerShell）一行下载并编译 AttributeController.exe',
        code: [
          `$u="${AC_ZIP}"`,
          String.raw`$d="$HOME\attribute-controller-build"`,
          'Remove-Item -Recurse -Force $d -ErrorAction SilentlyContinue',
          'New-Item -ItemType Directory -Force $d | Out-Null',
          String.raw`Invoke-WebRequest -Uri $u -OutFile "$d\src.zip"`,
          String.raw`Expand-Archive -Force "$d\src.zip" -DestinationPath $d`,
          String.raw`Set-Location "$d\attribute_controller"`,
          '$env:GOOS="windows"',
          '$env:GOARCH="amd64"',
          'go build -trimpath -ldflags="-s -w -H=windowsgui" -o AttributeController.exe .',
          String.raw`Write-Host "编译完成: $d\attribute_controller\AttributeController.exe"`
        ].join('; ')
      },
      mac: {
        id: 'ac-mac-one',
        label: 'macOS（Terminal / zsh）一行下载并编译 AttributeController',
        code: [
          'd="$HOME/attribute-controller-build"',
          'rm -rf "$d"',
          'mkdir -p "$d"',
          `curl -fsSL "${AC_ZIP}" -o "$d/src.zip"`,
          'unzip -q "$d/src.zip" -d "$d"',
          'cd "$d/attribute_controller"',
          'go build -trimpath -ldflags="-s -w" -o AttributeController .',
          'chmod +x AttributeController',
          'echo "编译完成: $d/attribute_controller/AttributeController"'
        ].join(' && ')
      }
    },
    steps: {
      windows: {
        id: 'ac-win-step',
        label: 'Windows（PowerShell）分步编译',
        code: [
          '# 1. 进入解压后的源码目录',
          'cd attribute_controller',
          '',
          '# 2. 编译 Windows x64 无黑框可执行文件',
          '$env:GOOS="windows"; $env:GOARCH="amd64"',
          'go build -trimpath -ldflags="-s -w -H=windowsgui" -o AttributeController.exe .',
          '',
          String.raw`# 产物位于当前目录: .\AttributeController.exe（双击即启动浏览器控制台）`
        ].join('\n')
      },
      mac: {
        id: 'ac-mac-step',
        label: 'macOS（Terminal / zsh）分步编译',
        code: [
          '# 1. 进入解压后的源码目录',
          'cd attribute_controller',
          '',
          '# 2. 编译当前 macOS 本机架构可执行文件（Apple Silicon / Intel 自动适配）',
          'go build -trimpath -ldflags="-s -w" -o AttributeController .',
          'chmod +x AttributeController',
          '',
          '# 3. 可选：在 macOS 上交叉编译 Windows x64 版本',
          'GOOS=windows GOARCH=amd64 go build -trimpath -ldflags="-s -w -H=windowsgui" -o AttributeController.exe .'
        ].join('\n')
      }
    },
    stepIntro: '解压 attribute-controller-src.zip 并进入 attribute_controller 目录后执行：',
    faqTitle: '运行参数与常见问题（必读）',
    faqs: [
      {
        q: 'Windows 启动方式',
        a: '双击 AttributeController.exe 会自动在默认浏览器打开控制台，默认读取 %APPDATA%\\Godot\\app_userdata\\godot-2d-turn-based。若自定义了游戏用户目录，可传入 .\\AttributeController.exe -data "D:\\Games\\MyGameData"。'
      },
      {
        q: 'macOS / Linux 启动方式（重要）',
        a: '非 Windows 平台由 platform_unix.go 编译，不会自动探测默认路径或自动拉起浏览器，必须显式传入 -data（绝对路径）与 -no-browser 参数。运行后把终端输出的 http://127.0.0.1:... 地址复制到浏览器打开。',
        command: {
          id: 'ac-mac-run',
          label: 'macOS 运行示例',
          code: './AttributeController -data "$HOME/Library/Application Support/Godot/app_userdata/godot-2d-turn-based" -no-browser'
        }
      },
      {
        q: '安全与隔离边界',
        a: '控制器仅绑定本机 127.0.0.1 随机端口与一次性令牌，不修改游戏本体，只读写 user://attribute_controller 下的配置文件；关闭页面后会自动停止并清理在线租约。'
      },
      {
        q: 'Windows SmartScreen / macOS 权限',
        a: '本地编译的二进制文件如遇系统拦截，Windows 选择“更多信息 → 仍要运行”，macOS 执行 chmod +x AttributeController 即可运行。'
      }
    ],
    versions: [
      {
        version: 'v1.0.0',
        releasedAt: '2027-01-01',
        title: '首次公开发布源码与自行编译指南',
        highlights: [
          '公开完整 Go 源码与内嵌 Web 控制台，并提供官方源码 ZIP 下载。',
          '源码目录自包含 catalog.json 与 web/ 资源，解压后直接 go build 即可编译 Windows .exe 或 macOS 可执行文件。',
          '支持多配置标签、角色/怪物/道具/装备/魔法等分类的实时属性映射。',
          '提供角色、怪物、装备、道具四张实机控制台总览截图。'
        ],
        screenshots: [
          'attribute-controller-01-characters.webp',
          'attribute-controller-02-monsters.webp',
          'attribute-controller-03-equipment.webp',
          'attribute-controller-04-items.webp'
        ]
      }
    ]
  }
]

export function findLocalTool(slug: string): LocalTool | undefined {
  return localTools.find((t) => t.slug === slug)
}

export function localToolShotSrc(file: string, baseUrl: string = import.meta.env.BASE_URL || '/'): string {
  return `${baseUrl}images/local-tools/${file}`
}

export function localToolZipUrl(tool: LocalTool, baseUrl: string = import.meta.env.BASE_URL || '/'): string {
  return `${baseUrl}downloads/${tool.zipFile}`
}

/** 版本历史按更新时间倒序（同日按版本号倒序） */
export function sortedVersions(tool: LocalTool): LocalToolVersion[] {
  return [...tool.versions].sort((a, b) => {
    if (a.releasedAt !== b.releasedAt) return a.releasedAt < b.releasedAt ? 1 : -1
    return b.version.localeCompare(a.version, undefined, { numeric: true })
  })
}

export function versionScreenshots(tool: LocalTool, version: LocalToolVersion): LocalToolScreenshot[] {
  return version.screenshots
    .map((file) => tool.screenshots.find((s) => s.file === file))
    .filter((s): s is LocalToolScreenshot => Boolean(s))
}
