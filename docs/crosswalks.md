# 职业编码怎样连接

先确认来源变量的国家、分类年份、位数，再选对应方向。六位美国 SOC 和带小数点的 O*NET®-SOC 细码处于不同层级。英国 SOC 2010 与美国 SOC 2010 也有不同的定义。

| 手上的编码 | 从哪里开始 |
|---|---|
| O*NET-SOC 2019 | 按完整文本码连接职业主表及现行分数。主表列名是 `O*NET-SOC Code`，研究分数表常用 `onet_soc_code`。 |
| O*NET-SOC 2010 | 若研究直接提供旧码表，优先用它。跨版时按两个版本的官方细码对照，保留所有前身或后继。[细码跨版 CSV](../data/crosswalks/onet2010_to_onet2019.csv) |
| 美国 SOC 2018、2010、2000 | SOC 2018 可按母职业寻找 O*NET-SOC 2019 细职业，再早的版本先走国内跨版表。[2019 细码至 2018 母码](../data/crosswalks/onet2019_to_soc2018.csv) · [2010 至 2018](../data/crosswalks/soc2010_to_soc2018.csv) · [2000 至 2010](../data/crosswalks/soc2000_to_soc2010.csv) |
| ISCO-08 | 研究已有原生 ISCO 分数时直接按原版、位数和条件连接。需要美国细码时，`isco08-bls` 先走 BLS 的 ISCO-08 → US SOC 2010，再跨版。436 个四位原码中，123 个最终只有一个候选，313 个有多个候选。BLS 的两个三位组 211 和 315 单列在另一条路线。[ISCO 出发的 BLS 表](../data/crosswalks/isco08_to_soc2010.csv) · [美国 SOC 出发的 BLS 表](../data/crosswalks/soc2010_to_isco08.csv) |
| ISCO-88、ISCO-88(COM) | 标准 ISCO-88 可查 ILO 跨版或 IBS 经美国 SOC 2000 的路线。IBS 提供 Stata 数据和逐步取均值的代码。欧洲共同体变体 ISCO-88(COM) 需单独确认，各研究对就业身份、机构规模等条件也可能有要求。[ILO 分类与对照](https://ilostat.ilo.org/methods/concepts-and-definitions/classification-occupation/) · [IBS 数据包](https://ibs.org.pl/en/resources/occupation-classifications-crosswalks-from-onet-soc-to-isco/) · [IBS 一页方法 PDF](https://ibs.org.pl/app/uploads/2016/04/onetsoc_to_isco_cws_ibs_en.pdf) |
| 英国 SOC 或 UKHLS 职业变量 | UK SOC 2010 有 Nesta 代表职业路线及 ONS → ISCO 路线。2020 有 ASPECTT 反查及 ONS 路线。UKHLS 需先核对波次、变量和访问版本。压缩组要按该波成员聚合。[Nesta](https://www.nesta.org.uk/report/the-future-of-skills-employment-in-2030/) · [ONS SOC 2010](https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2010) · [Cowan 与 Spearing 复现包](https://github.com/Joe-spearing/Remote_work_replication) |
| 美国 Census 2018、ACS | 与劳动统计表联用时，先查 Census 职业码。本仓提供 792 条 CDC/NIOSH 直接明列的美国 SOC 2018 至 Census 2018 关系，保留 Census 码前导零。合并职业另查官方说明。[直接对应 CSV](../data/crosswalks/soc2018_to_census2018_direct.csv) · [Census 代码表](https://www.census.gov/topics/employment/industry-occupation/guidance/code-lists.html) |
| 加拿大 NOC、澳大利亚 ANZSCO / OSCA、中国 CFPS、新加坡 SSOC、法国 PCS 等 | 在路线目录找版本及每一步的来源。CFPS 的不同国际码列有不同定义。职业名称近似、词条数、就业人数与转换概率各有不同用途。[40 条路线](../catalog/crosswalks.jsonl) · [51 项原表与方向](../catalog/crosswalk-sources.csv) |

## 如何读候选表

[候选表](../data/crosswalks/candidates.csv) 给出 22 条路线。先按 `route_id` 选路线，再读 `source_code`。同一原码可以出现多行。各路线的来源机构、转换方向和计数分别见[路线目录](../catalog/crosswalks.jsonl)和[步骤目录](../catalog/crosswalk-steps.jsonl)。路线目录中 `candidate_table=null` 表示可沿公开来源获取，并仅在仓内提供方法、来源和数量摘要。

| `source_status` | 对赋分的含义 |
|---|---|
| `single` | 所用对照表的各分支都已走通，最后只剩一个细码。还须核实该职业有无所需分数。 |
| `multiple` | 所有分支接通，但有多个目标。应保留候选，或使用研究说明中有依据的赋值法。 |
| `partial` | 有有效候选，也有中断分支。只用幸存分支会改变来源职业的构成。 |
| `unmapped` | 来源表含该码，但整条路线没有有效目标。查询返回的 `key_absent` 则表示该路线中未列输入原码。 |

例如，`python3 scripts/query.py route isco08-bls 1111` 返回美国 Legislators（`11-1031.00`）。同一路线的 `0110` 会返回八个候选，必须保留开头的 0。将后一项展开再接至个人数据，会让该组每人出现八次。只有掌握给定来源职业、目标方向和相应人口的分配权重时，才能将八项合成为具有该人口解释的加权值。

`n_distinct_targets` 数最终细码，`n_paths_to_this_target` 数通往该细码的路径，`n_incomplete_paths` 数中断路径。路径条数不衡量就业人数。BLS 原表中的星号标记原方向的部分对应，应查相应方向的工作表。覆盖量以桥表所列来源职业为分母，分析特定调查时需按实际样本重新计算匹配率。

## 随仓对照表的来源与许可

- 美国 SOC 跨版、BLS 双方向 ISCO 表和 OOH 的上游来源为 U.S. Bureau of Labor Statistics。此处摘取官方代码行，统一 CSV 编码，在候选表中串联并对终点去重。BLS 发布的此类表为公共领域资料。[BLS 跨版](https://www.bls.gov/soc/2018/crosswalks.htm) · [BLS 双方向工作簿](https://www.bls.gov/soc/soccrosswalks.htm) · [BLS 版权](https://www.bls.gov/bls/linksite.htm)
- O*NET-SOC 分类、名称、版本对照和经资源中心提供的 DOT、RAPIDS、OOH 等表归各官方来源。O*NET Resource Center 由 U.S. Department of Labor, Employment and Training Administration（USDOL/ETA）提供，使用其 CC BY 4.0 许可。项目转换为 CSV、选择字段、连接后续目标并计算路径数。USDOL/ETA 未审核或认可这些改编。O*NET® 为其商标。[分类表](https://www.onetcenter.org/taxonomy.html) · [其他对照与逐表来源](https://www.onetcenter.org/crosswalks.html) · [资源中心许可](https://www.onetcenter.org/license.html) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- 美国 Census 直接对照摘取自 CDC/NIOSH 的 NIOCCS 职业工作簿。这里保留工作簿直接明列的代码关系。Source: CDC/NIOSH. 原件可在 CDC 免费获取。本项目及所列链接不代表 CDC、HHS 或美国政府认可。[NIOCCS 官方原表](https://csams.cdc.gov/nioccs/NIOCCSOccupationCoding.xlsx) · [CDC 使用条件](https://www.cdc.gov/other/agencymaterials.html)
- 英国路线按 UK Office for National Statistics 的 SOC 2010/2020 对照或称谓索引接到 ISCO，再转换为美国细码。Contains public sector information licensed under the Open Government Licence v3.0. © Crown copyright. 称谓索引只用于提取可能的目标。[ONS 来源和条款](https://www.ons.gov.uk/help/terms-conditions) · [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)
- 加拿大路线使用 NOC 2011 至 ISCO-08、NOC 2016 v1.3 至美国 SOC 2018，以及 2021 年人口普查的 NOC 2021/2016 经验对应。Adapted from Statistics Canada, National Occupational Classification concordances (2011, 2016 v1.3) and 2021 Census NOC empirical concordance. This does not constitute an endorsement by Statistics Canada of this product. 候选表只保留跨到终点的代码路径。[NOC 2011](https://www.statcan.gc.ca/en/subjects/standard/noc/2011/noc2011-isco2008) · [NOC 2016](https://www.statcan.gc.ca/en/statistical-programs/document/noc2016v1_3-soc2018US) · [NOC 2021](https://www150.statcan.gc.ca/n1/en/catalogue/98260007) · [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence)
- 澳大利亚路线改编自 Australian Bureau of Statistics 的 ANZSCO 2022 与 OSCA 2024 v1.0 对照，保留经 ISCO 到美国细码的可达关系。© Commonwealth of Australia, CC BY 4.0。[ANZSCO 原表](https://www.abs.gov.au/statistics/classifications/anzsco-australian-and-new-zealand-standard-classification-occupations/2022) · [OSCA 原表](https://www.abs.gov.au/statistics/classifications/osca-occupation-standard-classification-australia/2024-version-1-0/data-downloads) · [ABS 版权](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer)
- ESCO 语义对应改编自 European Commission 与美国 O*NET 项目的联合发布表，按 ESCO 1.1.0 职业的 ISCO 归属连接，保留匹配类型及部分直接指向 ISCO 组的路线。若要复核经 ESCO 匹配的研究分数，可直接从[O*NET 出发的逐条明细](../data/crosswalks/onet2019_to_isco08_via_esco.csv)开始，按研究原始位数核对所有候选。© European Union，欧委会内容采用 CC BY 4.0，O*NET 数据按其原许可署名。[欧委会官方对照](https://esco.ec.europa.eu/en/use-esco/other-crosswalks) · [欧委会再利用条款](https://commission.europa.eu/legal-notice_en)
