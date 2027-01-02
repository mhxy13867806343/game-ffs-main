# 坠星礁探索区域 Implementation Plan

> **For agentic workers:** 按本仓库连续开发分工执行；实施沿 superpowers:executing-plans 或 subagent-driven-development，精确认领、串行中央接点，不另建聊天。

**Goal:** 交付可实际登礁、调查、存读和返海的新区域与配套图片。
**Architecture:** project-native 分层地砖、透明道具、独立碰撞/调查数据，复用共用 StoryMap 和原保存链。仅新地点适配乘船主动入口，原城镇准入不扩大。
**Tech Stack:** Godot/GDScript、JSON、PNG、原 SQLite；内置 image_gen，脚本仅切图/缩放/元数据与验证。
**Spec:** [已批准方案](RUIN_METEOR_REEF_DESIGN_2026-10-25.md)。

## Global Constraints

地图1280×960；原海标2380,320/独立候选船位2428,320；loc_ruin_meteor独立于meteor_sea。仅本区新图，无Boss/奖励/主线/数值/自然战斗；串行私profile/DB/engine，原红保留，本人本地提交不push。

## Review Focus

- 错载具/无船不得登礁；原城镇仍拒船态。
- owner/cycle/host变更不能完成旧转场或释放新锁。
- 冷读保合法礁内脚点；非法落点不进海水或坑体。
- 返海恢复ship且落在完整身体净空的海面，重武装前不自动重进。
- 视觉轮廓与完整碰撞一致，玩家调查与环路不被大图遮没。

## Task 1: 素材与独立环境

Files: `assets/maps/ruin-meteor/**`、`json/maps/ruin_meteor_visual.json`、`gdscripts/scene/map/ruin_meteor_environment.gd`。
Interfaces: `supports_map(map_id)` 仅ruin_meteor；沿现父环境 `resolve_spawn(point:Vector2)->Vector2` 保合法脚点；视觉JSON明确地砖/props/完整blockers/调查点/出口。

- [x] 根生成海蚀礁壁和陨石坑/残骸两类独立素材；先看现参考，保每份提示词与原图。采用tile_mode/项目地砖+separate_props/precise_shapes/interactive_scene_objects/project-native。两运行图实际alpha/尺寸已核，已交地图owner；环境/整景验收仍未完成。
- [ ] 独立环境沿现石质/海湾实现1280×960环路、南登岸；冻结真实图的尺寸/脚点/碰撞。未到新图前只设计，不用程序绘画代替最终图。
- [ ] 外置私验证核入口→三调查点→出口真实完整身体与点击路线、坑海拒行、合法/非法resolve_spawn；零档案或业务变化。
- [ ] 观察原生图、角色前后遮挡和整景；本地提交本人素材/独立环境，不收同行中央。

## Task 2: 登礁、调查与返海

Files: 新 `gdscripts/scene/world/ruin_meteor_travel.gd`/调查模块；中央 `map_world.gd`、`story_map_catalog.gd`、`story_map_scene.gd`、必要最小 `story_map_data.gd`/原save恢复适配；地区目录按现接口同步。
Interfaces: `install_world(host)` 仅真实大陆/ship近身主动入口；`install_map(host)` 仅新地图调查/返回；原request捕获和加载器仍管理转场。独立模块方法名由实施者沿现例冻结并写交接。

- [ ] 先列精确claim并核源/dirty；唯一中央owner读新环境接口，原港口/速度/海岸不改。
- [ ] 写最小外置反例：无船/非ship/远距/旧owner不能登；合法入口设置map_id与ship停泊状态；失败保原现场。
- [ ] 登记ruin_meteor、ship解锁和明确world_exit_position。调查三处只原对白，无新剧情奖励；返回ship海位且防反弹。
- [ ] 私原生实际进出及错载具拒绝、过期回调、调查取消；保存→新进程冷读→原菜单返回→返海核真实DB与源seed。
- [ ] 只本人路径本地提交，清理ownedPID/profile，中央明确释放。

## Task 3: 集成、展示和证据

- [ ] 根核Task1/2正式SHA和接口再消费；必要增量只针对新地图交界，不重跑旧绿矩阵。
- [ ] 展示实际生成素材及引擎整景/调查图；区分设计稿、代理技术审阅、私运行与真人视觉批准。
- [ ] 在本方案及唯一新verification README记录真实结果/原红警告/限制/提交/认领释放，保共享COORDINATION外来dirty，不push。
- [ ] 完成后继续管理现有15聊天；没有新批准范围时定向监听，不把重复验证当新功能。
