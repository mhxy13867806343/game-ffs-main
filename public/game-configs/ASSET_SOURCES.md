# 游戏素材与开源资源站点速查手册

本手册整理了制作与扩展本 2D 像素回合制 RPG 所需的**免费 / 开源 / 商用友好**音效、音乐、像素图、特效、UI 与字体网站，供团队成员或二次开发直接查阅（机读版本见 `configs/asset_sources_and_credits.json`）。

> **商用合规小贴士**：优先选用 **CC0**（公有领域，免费商用且免署名）或 **SIL OFL / MIT**；使用 **CC-BY** 素材时，请务必在游戏片尾制作人员名单及 `configs/open_source_licenses.json` 中保留原作者署名。

---

## 一、音效与环境声（SFX / Ambience）
| 站点 / 工具 | 网址 | 常见协议 | 特点与用途 |
| :--- | :--- | :--- | :--- |
| **Freesound** | https://freesound.org/ | 混合（请勾选 **CC0**） | 全球最大音效/环境声库，搜索筛选 CC0 即可免费商用 |
| **Kenney Audio** | https://kenney.nl/assets?q=audio | **CC0 1.0** | 100% 免署名商用，含 UI、RPG、脚步、战斗音效包 |
| **OpenGameArt SFX** | https://opengameart.org/ | CC0 / CC-BY | 老牌开源游戏音效库，按协议筛选 |
| **jsfxr** | https://sfxr.me/ | MIT / 开源工具 | 浏览器一键生成 8/16-bit 复古金币、受击、升级 WAV 音效 |
| **Pixabay Audio** | https://pixabay.com/sound-effects/ | Pixabay 免费商用 | 免费环境声、金属打击与界面提示音 |

## 二、背景音乐（BGM）
| 站点 | 网址 | 常见协议 | 特点与用途 |
| :--- | :--- | :--- | :--- |
| **FreePD** | https://freepd.com/ | **CC0 1.0** | 100% 公有领域背景音乐，按情绪分类，免署名商用 |
| **OpenGameArt Music** | https://opengameart.org/ | CC0 / CC-BY | 大量 JRPG 城镇、迷宫、Boss 战循环原声 |
| **Incompetech** | https://incompetech.com/music/royalty-free/music.html | CC-BY 4.0（需署名） | 经典免版税游戏配乐库，按情绪与节奏筛选 |
| **Free Music Archive** | https://freemusicarchive.org/ | CC0 / CC-BY | 独立音乐人免费配乐，下载前核对单曲协议 |
| **itch.io Free Music** | https://itch.io/game-assets/free/tag-music | 见各页面 | 丰富像素风 / 复古 JRPG 免费音乐包 |

## 三、像素图片、精灵与地图瓦片（Sprites & Tilesets）
| 站点 | 网址 | 常见协议 | 特点与用途 |
| :--- | :--- | :--- | :--- |
| **Kenney.nl** | https://kenney.nl/assets | **CC0 1.0** | 100% 免署名商用，RPG 瓦片、图标、UI、键位提示风格极统一 |
| **OpenGameArt.org** | https://opengameart.org/ | CC0 / CC-BY | 海量开源 2D RPG 角色、怪物、道具图标与地图瓦片 |
| **Liberated Pixel Cup (LPC)** | https://opengameart.org/content/liberated-pixel-cup-lpc-base-assets-sprites-map-tiles | CC-BY-SA / GPL | 统一画风的 2D RPG 角色换装行走图与地图瓦片 |
| **itch.io Free Pixel Art** | https://itch.io/game-assets/free/tag-pixel-art/tag-cc0 | CC0 / 见各包 | 现代 16-bit 精品地牢、城镇、道具与战斗精灵表 |
| **0x72 Dungeon Tileset** | https://0x72.itch.io/dungeontileset-ii | **CC0 1.0** | 经典 16×16 清晰像素地牢瓦片与怪物精灵 |
| **Lospec Palette List** | https://lospec.com/palette-list | 免费社区 | 复古 8/16-bit 像素调色板参考，统一美术色系 |

## 四、技能特效（VFX）与键鼠 UI 图标
- **patch-gg/pixelfx（本项目核心像素特效源）**：https://github.com/patch-gg/pixelfx （244+ 代码驱动像素特效，配合 `tools/import_vfx_spritesheet.py` 转为 128×128 `SpriteFrames .tres`）
- **FrameRonin**：https://frameronin.com/ （64/128/256px 透明像素特效序列帧补充）
- **haowg/GODOT-VFX-LIBRARY**：https://github.com/haowg/GODOT-VFX-LIBRARY （Godot 4 2D 粒子与战斗状态 Shader 库）
- **Jeff-FX-forge**：https://github.com/Smidle/Jeff-FX-forge （Godot 像素特效预设参考）
- **TextureCreate**：https://gameanimation.info/texture-create/ （程序化 Noise/Dissolve 贴图生成）
- **itch.io Free Pixel VFX**：https://itch.io/game-assets/free/tag-vfx/tag-pixel-art
- **Kenney Input Prompts（CC0）**：https://kenney.nl/assets/input-prompts （键盘、鼠标、Xbox/PS/Switch 全套按键图标）

## 附：本项目常用中文免费音效补充站（见仓库 `README.md`）
- **小森平免费音效**：https://taira-komori.net/freesoundtw.html
- **耳聆网**：https://www.ear0.com/
- **爱给网音效**：https://www.aigei.com/sound/class/

## 五、开源字体（Fonts）
- **Fusion Pixel Font（缝合像素字体，SIL OFL 1.1）**：https://github.com/TakWolf/fusion-pixel-font （完美支持中日英三语像素字）
- **Google Fonts / Noto Sans CJK（SIL OFL 1.1）**：https://fonts.google.com/noto （免费开源高清晰度中日英字体）
