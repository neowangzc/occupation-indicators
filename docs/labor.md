# 美国职业劳动力统计

四张表提供美国劳动统计局（BLS）与人口普查局（U.S. Census Bureau）的全国职业汇总统计。职业代码按文本读取，空值表示缺数；发表的零值保留。

| 文件 | 行的单位 | 指标和参考期 |
|---|---|---|
| [oews_2025.csv](../data/labor/oews_2025.csv) | 830 个 OEWS 发布细职业 | 2025 年 5 月受雇岗位数、平均时薪、平均年薪和时薪中位数 |
| [employment_projections_2025_2035.csv](../data/labor/employment_projections_2025_2035.csv) | 831 个 National Employment Matrix 职业条目 | 2025 基年就业、2035 预测就业、十年变化、年均职业机会、工资及典型入职要求 |
| [ors_2025.csv](../data/labor/ors_2025.csv) | 226 个 SOC 职业的 1,506 个职业×指标组合 | ORS 第三波、2025 参考年，七种工作条件下的工人百分比 |
| [acs_2019_2024.csv](../data/labor/acs_2019_2024.csv) | 每年 565 个 Census 2018 代码，共 1,130 行 | 2019、2024 年职业人数、女性和大学学历占比、劳动收入中位数及误差范围 |

## 岗位数、工资与预测

OEWS 是机构调查，`employment_jobs` 的单位为受雇岗位，未纳入自雇者。`hourly` 和 `annual` 工资分别以美元/小时与美元/年计，部分职业只发布一种时间口径。项目将同一批次的全国表与详细职业代码表对齐，并保留下层职业行。[2025 年 5 月 OEWS 发布表](https://www.bls.gov/oes/tables.htm) · [当期职业列表](https://www.bls.gov/oes/2025/may/oes_stru.htm)

就业预测表取 BLS 表 1.2 的 Line item。`_thousands` 为千个岗位，`_pct` 为百分比，工资为 2025 年美元/年。就业预测涵盖自雇者。预计年均职业机会综合了就业净变化及为补充转行、退出劳动力队伍人员产生的需求。入职学历、相关经验和在岗培训保留 BLS 类别。[表 1.2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.htm) · [就业预测定义](https://www.bls.gov/emp/documentation/definitions.htm)

## ORS 的点估计和界限

2025 年第三波初步估计合并 2023 年 8 月至 2025 年 7 月的机构调查。范围包括私人部门和州、地方政府，排除自雇者、联邦政府、军队、农业及私人家庭雇员。项目在当期完整工作簿中选取有详细 SOC 码的七项指标。[2026 年 1 月 16 日发布公报](https://www.bls.gov/news.release/archives/ors_01162026.htm) · [当期工作簿存档](https://web.archive.org/web/20260613073404id_/https://www.bls.gov/web/ors/ors-complete-dataset.xlsx)

| 指标（均以 `ors_` 开头、以 `_pct` 结尾） | 在该职业中，有多少比例的工人具备这一条件 |
|---|---|
| pause_control | 能在计划休息时间外自行短暂停工且无须他人顶替 |
| self_paced | 主要自行决定工作进度 |
| schedule_varies | 工作日、时段或每周工时随雇主排班变化 |
| sit_stand_choice | 执行关键任务时通常可自行选择坐立 |
| telework_allowed | 岗位允许经雇主同意、按常规安排在家完成部分工时的关键任务 |
| supervises_others | 监督或带领同事 |
| supervisor_present | 主管或领班通常在同一工作区域 |

`kind=point` 的 1,053 行在 `point_pct` 中给出点值；`upper_exclusive` 的 364 行和 `lower_exclusive` 的 89 行在 `bound_pct` 中给出严格上、下界。例如 `reported=<0.5` 意为低于 0.5%。`se_reported` 为标准误（百分点），横线须结合 `se_footnote`，6 表示低于 0.5 个百分点，15 表示标准误无法提供。估计、标准误、序列各自的原脚注按列保留，可按 `series_id` 和 `estimate_code` 回查工作簿。[BLS 数据入口](https://www.bls.gov/ors/data.htm)

## ACS 职业构成和收入

数据来自 2019 和 2024 ACS 各年度详细职业表 1、2，统计总体为美国 25–64 岁、全年全职工作且有劳动收入的平民就业者，不含波多黎各。项目按规范化职称与官方代码表唯一匹配，保存四位 Census 2018 代码；例如 `0010` 为 Chief executives。`workers_n` 为估计人数；`women_pct` 和 `bachelors_plus_pct` 分别为女性及学士以上（含学士）占比。三项 `median_earnings_usd` 指标分别给出全体、男性和女性的过去十二个月劳动收入中位数，金额为各年美元。每个估计配有 `_moe`，单位分别为人、百分点或美元；估计值加减该值为 90% 置信区间。[两期官方汇总表](https://www.census.gov/data/tables/time-series/demo/industry-occupation/acs-tables.html) · [官方代码表](https://www.census.gov/topics/employment/industry-occupation/guidance/code-lists.html)

## 如何连接职业

连接 O*NET® 31.0 时，先用官方关系取六位 SOC 2018 父码，再与 ORS 的 `soc2018`、OEWS 的 `oews2025_code` 或就业预测的 `nem2025_code` 按码核对。OEWS 和就业预测均有合并发布职业。一个父码下的多个 O*NET 细职业可共享同一估计；汇总岗位数时先按发布码去重。ACS 另需 SOC 2018 至 Census 2018 对照，例如 SOC `11-1011` 对应 Census `0010`。合并组和一对多关系应保留映射状态。[O*NET 职业分类](https://www.onetcenter.org/taxonomy.html) · [BLS 就业矩阵对照](https://www.bls.gov/emp/data/occupational-data.htm) · [人口普查局代码对照](https://www.census.gov/topics/employment/industry-occupation/guidance/code-lists.html)

## 来源署名

BLS 官方统计属于公共领域，BLS 要求使用者注明来源。Census Bureau 雇员履职制作的数据作品在美国通常不受版权保护。此处仅整理上述机构的职业统计数值和分类标签，项目对列名与数据布局作了调整。[BLS 版权说明](https://www.bls.gov/opub/copyright-information.htm) · [Census Bureau 公开获取政策](https://www2.census.gov/foia/ds_policies/ds027.pdf)
