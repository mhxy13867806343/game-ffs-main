# 黎恩关与晨辉北门独立静态

原地名册219行loc_liene_gate1840/540、王宫西郊外东；295行loc_palace_north1960/280、北溟南岸东曜岭西；558行过场关口可复用现剧情图。两处不是原王宫大厅/侧厅或郊外道路的等价身份，本轮仅独立静态liene_gate/palace_north，不接世界入口、守卫门禁、通行许可或序章推进。

原王宫floor-1/carpet-1/wall-1两倍平铺，四完整墙/四24边界。门框沿village_interiors的ToSideHall原96PNG/centered=false/两倍/offset[-48,-91]，左右完整身体分别[-68,-130,26,112]与[42,-130,26,112]，一原图不拆/不翻转；门洞84像素净宽保留，不加横跨门洞假身体。门框在640/480或640/576，肩墙从门框图像外沿两侧起，不覆盖图像。共9StaticBody、10RectangleShape；新子类只两ID/JSON，复用现母组件完整多矩形道具，不调用RegionalHouseEntrances安装Area与回调。

黎恩关西200/512为郊外、东1080/512为王宫文字；晨辉北门北640/120为北岸、南640/880为王宫文字。落点640/780，室名640/700。冻结外部六项测试后缺组件RED，再当前生产GREEN；每室两来源八目标16原公开精确路径共32，真实Circle16 offset16/17余量/8px物理、所有身体完整节点状态守恒。两项原门框遮挡复原、两柱始终阻挡，实际路线穿原门洞。私QA只在新用例完整复制既有几何核验，shape数由冻结原门框两柱声明精确核，其它身体仍1shape，未放宽旧公共用例。四原PNG实际CTEX/sourceMD5、门框alpha与墙零相交留证。根tests/GUT有意删除保持，不称自然完整关卡/全客户端或真人视觉验收。

专项6/6、4678断言通过，32精确公开路径穿原门洞，9身体/10完整矩形与门框遮挡复原；actual私DB/profile/PID已核，见[证据](verification/palace-gates-static-components-20261023/README.md)及[技术图](diagrams/palace-gates-20261023.svg)。
