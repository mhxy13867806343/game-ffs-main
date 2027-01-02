# 沉舟滩单层残骸静态组件

原室内地志沉舟滩：海标80/1240、一层甲板残骸、cape。独立未注册ID wreck_shoal沿loc_wreck_shoal后缀；与鬼子岛oni_sunken_wreck身份不同，不复制潮汐、蛇、宝箱或剧情。本轮只搭原稿布景，不接海标船只入口、自然明怪或推进。

复用原oni_wreck_environment的water海纹、village-interior floor-1木板/floor-2断木，全部两倍像素平铺。甲板224/160/832/688、南跳板560/848/160/88；两完整断木320/420/160/80和832/540/128/64沿原船骸合同。五个海面完整补集加四host边界及两断木共11身体，海上不可走，不缩碰撞、角色半径或移动余量。只有海标方向640/880文字及室名，零NPC/Area/楼梯/物品。

复用现有母组件boundary_blocks和逐房间材质选择，新子类仅声明自身ID及JSON路径。冻结外部私QA三项后先缺组件RED，再实际当前生产GREEN；两来源八目标16条原公开request_move精确路线，Circle16 offset16、17格余量、每8px真实物理检查；额外核海面/跳板。全部身体/节点/完整GS、Story、SQL、文件、音频等状态守恒。根tests/GUT有意删除不恢复。技术图纸非运行渲染、自然完整游戏或真人视觉验收。

专项3/3、2093断言通过，16精确公开路线与11完整身体，私DB/profile/PID清理已核；见[证据](verification/wreck-shoal-static-component-20261023/README.md)与[技术图](diagrams/wreck-shoal-20261023.svg)。
