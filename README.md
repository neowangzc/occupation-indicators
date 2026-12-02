# 职业指标资料库 · Occupational Indicators

按职业码查找研究分数，并将调查中的职业连接到 O*NET®-SOC 或 ISCO。收录的指标包括居家办公可行性、职业任务、AI 暴露、体力负担、工作自主性、社会地位和绿色任务等。可直接在 GitHub 阅读，也可用 Python 标准库离线查询。

**找研究**，从[按主题整理的 53 项研究](docs/studies.md)进入，每项都有原职业分类、指标及文献或数据来源。**直接取数**，从[随仓的 27 张研究分数表](docs/score-tables.md)选表。**手里已有调查职业码**，先看[职业编码连接指南](docs/crosswalks.md)。给 LLM 使用时，从 [llms.txt](llms.txt) 开始。

## 数据范围

| 内容 | 本仓提供 | 入口 |
|---|---|---|
| 研究指标 | 53 项正式研究或数据发布。目录记录 418 个对齐到 O*NET 的字段，以及 21 项研究的 453 条原生 ISCO 字段记录。两种数量都包含子维度、不同版本或适用条件。 | [研究](catalog/studies.jsonl) · [字段](catalog/fields.jsonl) · [文献版本与获取入口](catalog/papers.jsonl) |
| 可直接读取的研究分数 | 14 项正式研究及补充研究 DAIOE，共 15 项、27 张 CSV。10 项在 7 张表中提供现行 O*NET-SOC 数值，其余表使用原生 ISCO、旧版 O*NET-SOC、美国 SOC 或英国 SOC。 | [分数表目录](docs/score-tables.md) · [逐字段来源、许可与覆盖](data/research/fields.csv) |
| O*NET 官方基础数据 | 31.0 版的 1,016 个职业。能力原表覆盖其中 910 个，每个职业有 52 项能力的两种量尺。保留标准误、置信区间与质量标记。完整发行版的 45 张表另备字段目录和校验下载工具。 | [职业主表](data/onet/occupation_data.csv) · [能力原表](data/onet/abilities.csv) · [官方数据说明](docs/onet-notice.md) |
| 职业编码对照 | 40 条通向 O*NET-SOC 2019 的路线，22 条附逐码候选 CSV。另有 51 项按原表、方向或分层整理的资料条目。 | [候选表](data/crosswalks/candidates.csv) · [路线和来源](catalog/crosswalks.jsonl) · [读表方法](docs/crosswalks.md) |
| 劳动统计与补充专题 | 4 张美国全国职业统计表涵盖就业、工资、岗位要求、职业构成和收入。16 个补充入口还包括职业流动网络、职业执照、WORKBank 和英国调查应用。 | [劳动统计](docs/labor.md) · [补充专题](docs/supplements.md) |

目录收录的其他 39 项正式研究保留原文、分数或复算材料的来源和映射方法。文献目录按版本列出 55 条记录，仓内可直接阅读 [14 份许可明确的论文或报告 PDF](papers/README.md)。其余版本保留作者、期刊或机构入口。需要引用时，可根据研究登记区分期刊版、工作稿、方法文献和仅有相关材料的条目。

## 用一条命令查分数

在解压后的项目根目录运行以下命令。以 Dingel 与 Neiman 为例，`11-1011.00`（Chief Executives）在现行对齐表的 `dn_teleworkable` 为 **1**，表示该职业的全部工作按作者规则可在家完成。这个指标测量任务可行性；个人是否实际居家办公需要另有观测。用作者旧码表重建所有职业的结果和 171 个空值的来源，见[完整可复算例子](docs/telework-example.md)。

```sh
python3 scripts/query.py study dingel_neiman
python3 scripts/query.py score onet31_dingel_neiman dn_teleworkable onet_soc_code=11-1011.00
```

已有四位 ISCO-08 时，也可以查原生指标。第一条返回 `0110` 的职业活动强度 **2.5 MET**。第二条查询国际码 `1111` 的美国职业候选，结果为 `11-1031.00`（Legislators）。

```sh
python3 scripts/query.py score isco08_4d occupational_met code=0110
python3 scripts/query.py route isco08-bls 1111
```

查其他主题可运行 `python3 scripts/query.py search 职业地位`。数据表中的职业码一律按文本读取，保留前导零和小数后两位。按国家、行业、就业身份或年份分层的表须使用完整键。缺失值保留为空，实际零值保留为零。

## 完整官方发行版

只有需要其余官方数据表时才需联网。以下命令从 O*NET Resource Center 获取指定版本的原始 CSV ZIP，核对 SHA-256 后存入 `data/local/`。已有下载文件时可通过 `--zip` 使用同一项校验。[发行版与字段目录](docs/onet-notice.md)

```sh
python3 scripts/fetch_onet.py
```

## 引用与再利用

研究指标请引用原论文和所用的数据版本。经跨版或跨国映射取得的分数，还应记录路线、映射方向、对应数量和赋值规则。各表适用的许可及署名要求见[来源与许可](LICENSE.md)。数据整理快照为 2026 年 12 月 2 日。
