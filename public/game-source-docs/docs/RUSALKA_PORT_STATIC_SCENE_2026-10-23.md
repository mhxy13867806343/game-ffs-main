# 露莎父镇街景静态实现

原稿依据为 `game/world/maps/world_map_gazetteer.md` 的露莎镇条目、`world_map_town_layouts.md` 的两屋港棚布局及 `world_map_indoor_gazetteer.md` 的rusalka_inn父镇关联。仅室内旅馆和水道分支既存，父镇街景是本轮补齐范围；不替换已有旅馆、水道或海角镇。

两屋沿通用村庄上排，港棚复用已获准潮灯网棚。5条原村庄路径及房屋160×120、港棚220×28完整身体保持，2倍图像与offset沿资产合同。南向大陆、东向卡文渡均未接。原稿对下水道同时写西侧与右1080/520，本轮仅用右点作静态文字占位，正式门户方向仍待定，不触发互传。两个右侧文字标签32高、间距8像素。

只新增TownServiceStatic子类的ID与JSON数据；不新增美术、人物、交互Area、服务、船路、状态旗或主线。未注册地图，不能称已完成自然游玩或正式世界接入。默认私QA点640/780、1008/520是实现约定。

专项4/4、2794断言及16精确公开路径、7完整身体、两类遮挡复原通过；actual私DB/profile/PID已核，见[证据](verification/rusalka-port-static-component-20261023/README.md)及[技术图](diagrams/rusalka-port-20261023.svg)。
