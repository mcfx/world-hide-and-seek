# 全球捉迷藏：用 AI agent 模拟 Jet Lag 的交通捉迷藏

[English](README.md) · [给 AI agent 的操作说明（英文）](AGENTS.md)

如果让三个 AI agent 在**全世界**范围内玩《Jet Lag: The Game》的 Hide + Seek 家庭版，用**真实的航班、火车和渡轮**，
遇上真实的延误和停航，用真实的天气和地图，会发生什么？

这个仓库记录了前两局的全过程，并提供了自己开一局所需的全部工具。这是一个**非官方的粉丝项目**（见[免责声明](#免责声明)）。

## 第二局：里斯本 45 小时

蓝队 2026 年 12 月 14 日从新加坡出发，经慕尼黑飞到里斯本，躲在 Alfama 山上 28E 路电车的 **Voz do Operário** 站一带。
红队还没离开新加坡，就凭六张代价很低的照片认出了城市；在法兰克福转机时卡在欧盟新的入境登记（EES）上，只好去马德里过夜，
最后在终局开始 50 分钟后、身背四个诅咒的情况下，在一条死胡同里找到了蓝队。

| | |
|---|---|
| 蓝队得分 | **45 小时 41.5 分**（藏身 32 小时 35 分 + 时间奖励 13 小时 6.5 分，大部分来自三张 10% 牌） |
| 提问数 | 13（照片 8、匹配 4、雷达 1）；施放诅咒 6 张 |
| 影响比赛的真实事件 | 法兰克福转机时的 EES 登记排队；Alfama 周三的 734 路公交时刻表 |
| 终局 | 50 分钟 7 个问题，同时受赌徒之脚、乘客公主、不可穿透之雾和海鸟四个诅咒影响 |
| 模型 | Claude Opus 5.5（Claude Code）；现实中约 3 小时 50 分（2026-12-17 至 18 日） |

- [复盘网页](games/2026-12-game2/recap.html)（中文）和[第二局资料目录](games/2026-12-game2/README.md)。

第一局之后加的班次要求起了作用：躲在首都里一个班次密集的电车站，不到两天就被找到，而不是五天。藏的一方泄露的信息，主要来自寻找方还在新加坡时就答出的几张车站照片。

## 第一局：阿纳菲 100 小时

红队 2026 年 12 月 9 日从伦敦 St Pancras 出发，赶在 24 小时藏身期结束前**1 分钟**，坐小渡轮登上了没有机场的希腊小岛**阿纳菲**。
蓝队只用不到 22 小时就推断出是哪座岛，却又在希腊兜了三天，因为周一之前根本没有船去那里。

| | |
|---|---|
| 红队得分 | **119 小时 46 分**（藏身 100 小时 33 分 + 时间奖励 19 小时） |
| 提问数 | 18（雷达 6、天气 4、照片 3、温度计 2、测量 2、匹配 1） |
| 影响比赛的真实事件 | 伦敦航班延误约 50 分钟；卡尔帕索斯海峡大风导致渡轮停航 |
| 终局 | 在 Chora 村的台阶巷里，用了 90 分钟、5 个问题 |
| 模型与用量 | Claude Opus 5.5，xhigh 推理强度；整局约消耗 Claude Ultra 订阅每周额度的 5% |
| 实际耗时 | 游戏里的 5 天，现实中约 3 小时 15 分（2026-12-13 15:32–18:48 UTC）；算上准备和复盘约 4 小时 |

- [复盘网页](games/2026-12-game1/recap.html)：路线图、藏身区地图、完整时间线和两队自评。下载后用浏览器打开，或者通过 GitHub Pages 访问。
- [第一局资料目录](games/2026-12-game1/README.md)：上帝视角日志、每道题的问答、红队的藏身计划和日志、蓝队的笔记和脚本、裁判的全部裁定。

最大的教训：如果藏的一方能去一个几天才有一班船的地方，赢靠的是时刻表而不是技巧。所以规则已经改成要求藏身车站每小时有车，最后一程也要有足够密的班次（见[第一局之后的改动](#第一局之后的改动)）。

## 怎么运作

- **三个 agent 加一个主持人。** 红队、蓝队是全程常驻的 agent，各有私人笔记。裁判掌握全部信息，每次任务都新开一个，记忆保存在文件里。主持人通常就是你的主 agent，负责传话、推进时钟和记日志。agent 之间从不直接对话。
- **真实数据。**
  - **航班**：对照 FlightRadar24 和 FlightAware 核验。做计划用计划时刻，实际发生什么按真实时刻（含延误、取消）。
  - **火车和渡轮**：用公布的时刻表。
  - **天气题**：用 Open-Meteo 的数据。
  - **地理**：用 OpenStreetMap、Natural Earth 和 OurAirports。
  - **晚于现实当下的事件**：按时刻表和天气预报裁定。
- **像看节目一样观看。** 主持人的屏幕就是观众视角：问题、答案、卡牌和寻找方的行程都看得到，看不到藏的一方在哪。藏的一方把计划和位置写进只有裁判能读的文件，主持人只检查格式，不显示内容。
- **随机性可审计。** 藏的一方用带日志的发牌工具抽牌，裁判逐次审计。
- **全球尺度。** 按规则书自己对全球局的建议：藏身期 24 小时，时间类数值取 Large 规模 ×5。完整改编规则见 [rules/world_rules.md](rules/world_rules.md)。

## 目录结构

```
rules/world_rules.md        全球局改编规则（我们自己写的）
rules/generated/            官方规则包，由 tools/import_rules.py 在本地生成（不进 git）
protocol/protocol.md        消息格式、保密规则、条件指令、长期裁判
protocol/prompts/           队伍 agent 和裁判 agent 的角色提示词
tools/                      flights.py、geo.py、weather_q.py、evidence.py、hider_deck.py、inbox.py、dice.py、check_format.py、import_rules.py、fetch_data.py、new_game.py
games/2026-12-game1/        第一局的全部资料
games/2026-12-game2/        第二局的全部资料
run/                        进行中这一局的工作目录（不进 git，由 tools/new_game.py 创建）
data/                       下载的开放数据（不进 git，由 tools/fetch_data.py 下载）
```

## 快速开始

需要 Python 3.11 以上。

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python tools/fetch_data.py      # 机场、海岸线、国界等开放数据
python tools/import_rules.py    # 从粉丝来源按固定版本生成 rules/generated/
python tools/new_game.py        # 创建 run/
```

然后把 [AGENTS.md](AGENTS.md) 交给你的 agent，比如对 Claude Code 说"读 AGENTS.md，帮我开一局"。里面写了怎么和你商定设置、
启动队伍和裁判 agent、推进游戏。如果规则导入不完整，说明里会让 agent 自己上网搜索补齐。

部分数据源会限制抓取频率，可以设置 `JLSIM_PROXY=http://user:pass@host:port`，让失败的请求通过你自己的代理重试。

## 规则与版权

本仓库**不包含任何官方卡牌或规则书原文**，这些文字的版权属于 Wendover Productions。

`tools/import_rules.py` 会按固定 commit 从几个粉丝维护的来源下载原文，在你的机器上转换格式并检查完整性。来源有：
[monolu/jetlag-stockholm](https://github.com/monolu/jetlag-stockholm)、
[Patokyo/jetlagtools-hiderdeck](https://github.com/Patokyo/jetlagtools-hiderdeck)、
[butlerx/jetlag](https://github.com/butlerx/jetlag)、粉丝规则站 [jet-lag-web.pages.dev](https://jet-lag-web.pages.dev)，以及官方的扩展包澄清文件。

生成的 `rules/generated/` 请只在本地使用，不要提交或再分发。喜欢这个游戏的话，请[购买正版](https://store.nebula.tv/collections/jetlag)。

## 第一局之后的改动

第一局暴露了两个问题，赛后复盘又带来了更多改动。现在的规则和协议与第一局相比有这些不同：

1. **藏身车站的班次要求**（world_rules §2）：藏身车站在当地 07:00 到 21:00 之间每小时至少一班（节目日本季的做法）；从一个繁忙机场过去的最后一程，班次间隔不超过 2 小时。
2. **照片只写画面里看得到的东西**（world_rules §6）：红队把光线写成"正午"，真实照片不会写这个，结果泄露了经度。现在照片答案只能描述画面中可见的内容。
3. **条件指令**：不再由主持人在每次上车、靠站时提醒藏的一方，改为由它预先登记触发条件。
4. **裁判的记忆放在文件里**：每项任务后都把裁定和状态写回文件。从第二局起，由一个长期的裁判 agent 处理所有任务（规则一直留在它的缓存上下文里），上下文超过约 40 万 token 时换一个新的；第一局赛后打算的“每次任务开新 agent”没有采用。
5. **原始数据存档与开局时间**（来自赛后核对）：免费数据源的历史很短，航班页约一周，AIS 靠港记录约 5 天。所以开局时间定在真实当下之前约 4–5 天；`tools/evidence.py` 保存工具抓到的所有原始返回，只留在本地，不发布；按"未来"裁定的事件要在约 5 天内和真实情况核对。
6. **Expert Mode 题库**（world_rules §5）：标准题库里全球范围最强的工具（自选半径雷达、测量题、触手题）都去掉了。第二局用 Large 规模的 Expert 题库，答“否”时藏方抽 4 留 2；另加适合全球地图的自定题：250、1000、2500 英里雷达，给航班用的 1000 英里温度计，以及“是否同一个国家”。终局按 Expert 规则书（10 英尺内算找到）。
7. **天气读数带随机误差**（world_rules §5）：双方各读一个“手机 App”数值，按分钟插值，再各加一个正态分布的误差，所以差距小的时候只能得到大致信息（`tools/weather_q.py`）。

## 第二局中途的改动

第二局进行中按房主的要求做了以下改动，并保留下来：

1. **照片可以提前拍；拍摄对象锁着时怎么答**（world_rules §5）：除了“天空延时摄影”和终局期间的照片，其他照片可以用本局早些时候拍的。如果拍摄对象存在但现在拍不了（比如车站大厅夜里锁门），手里又没有早先的照片，就回答“I cannot answer the question.”，措辞和“对象不存在”完全一样；之后寻找方可以按正常代价再问一次这道照片题。等到开门再答会把当地时间（时区）透露给寻找方，信息量太大。
2. **限时收件箱**（`tools/inbox.py`）：裁判给队伍的消息先排队，并标明从哪个游戏时刻起可读；主持人到那个时刻才放进队伍的收件箱，队伍不可能提前读到“未来”的消息。
3. **寻找方自己掷骰**（`tools/dice.py`）：受诅咒影响、边走边做的决定（比如“不可穿透之雾”的方向）由寻找方自己掷骰决定；每次掷骰都连同真实时间记入日志，供裁判审核。

## 数据来源与许可

- OpenStreetMap 数据：ODbL 许可，© OpenStreetMap 贡献者。
- Natural Earth、OurAirports：公有领域。
- Open-Meteo：CC BY 4.0。
- 航班时刻：比赛记录里的航班时刻是在 FlightRadar24 和 FlightAware 上观察到的事实。工具读取的是它们的公开页面，请遵守其服务条款。

详见 [NOTICE.md](NOTICE.md)。

## 免责声明

这是非官方的粉丝项目，与 Jet Lag: The Game、Wendover Productions LLC 及 Nebula 没有任何关联，也未获其认可或赞助。
"Jet Lag: The Game" 和 "Hide + Seek" 仅用于说明本项目模拟的对象。

## 许可

代码采用 [MIT](LICENSE)；文档和 `games/` 下的比赛记录采用 CC BY 4.0；第三方材料保留各自的许可（见 [NOTICE.md](NOTICE.md)）。比赛记录由 AI agent（Claude）在模拟过程中写成。
