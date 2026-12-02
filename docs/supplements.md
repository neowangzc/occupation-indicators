# 补充专题与官方统计

本索引列出 53 项正式研究之外的 16 个补充入口。每项标明原始职业口径、时期和数值的取得方式。数据库和复算包请遵循原发布方的许可。机器可读版本见[补充目录](../catalog/supplements.jsonl)，四张美国劳动力统计表的单位及缺失口径见[劳动统计说明](labor.md)。

### Shao 等 · WORKBank 的工人自动化意愿与专家能力评分

美国 O*NET-SOC 职业×任务。2025 年 1–5 月。公开任务评分和元数据。844 项共同评分任务覆盖 104 个职业；职业等权汇总属于派生统计。 [来源 1](https://huggingface.co/datasets/SALT-NLP/WORKBank) · [来源 2](https://arxiv.org/abs/2506.06576)

### Engberg 等 · 动态 AI 职业暴露

美国 SOC 2010 六位×年。2012–2025，从作者 v1.1.1 仓库获取，SOC 2010 数值沿用 v1.1.0 的 2025 vintage。随附 772 个职业、14 年，共 10,808 个职业年；作者同时发布其他分类版本。 [来源 1](https://github.com/Magnus-L/daioe-pipeline/tree/v1.1.1)

仓库数据见 [soc2010_daioe_by_year.csv](../data/research/soc2010_daioe_by_year.csv)。

### Goldin · 时间灵活性及职业任务要求

美国 O*NET 工作情境、工作活动条目。2014 论文；当前库 31.0 为另版。论文讨论时间压力、与人接触、人际关系、工作结构和决策自由。可按条目重取；尚未确认作者发布了可直接合并的统一总分表。 [来源 1](https://doi.org/10.1257/aer.104.4.1091) · [来源 2](https://www.onetcenter.org/db_releases.html)

### Cowan、Spearing · 英国远程工作、孤独与心理健康

UKHLS 个人×波次；2019 职业映射至 ISCO-88。2019 基线，追踪至 2023；2026 年工作论文。作者仓库提供 O*NET 可远程性、含 ISCO-88 的映射表及复算代码。实际主要在家工作取自个人调查。家庭照护应用须另取照护变量，核对各波次职业版本和码位。 [来源 1](https://doi.org/10.3386/w34914) · [来源 2](https://github.com/Joe-spearing/Remote_work_replication)

### del Rio-Chanona 等 · CPS 职业转移网络

作者 ACS/IPUMS 四位职业起点×终点。2010 年 1 月至 2017 年 1 月；2021 论文。公开 464×464 的有向基准矩阵和节点字典。行归一权重含模型自环。 [来源 1](https://doi.org/10.1098/rsif.2020.0898) · [来源 2](https://zenodo.org/records/4453162)

### Schubert、Stansbury、Taska · 美国履历转职去向

美国 SOC 2010 六位起点×终点。2002–2016。公开 277,942 条边；731 个起点、819 个终点。分母为离开起点职业者，按此解释目的地份额。 [来源 1](https://doi.org/10.2139/ssrn.3599454) · [来源 2](https://github.com/gschubert/occ-mobility-data/tree/db4a0c7e49fce29c61c33888bea0f0dbe7592451)

### Feng、Liu、Lu · 中国招聘岗位年龄友好度

智联招聘职业小类中文名×年。2018、2023；2025 复算包，2026 期刊卷。作者公开六维语义分数与 LLM 评价；语义分数两期各覆盖 891、801 类。招聘平台小类须另外对照国标。 [来源 1](https://doi.org/10.1016/j.econmod.2025.107399) · [来源 2](https://doi.org/10.17632/ds4fpbxwdm.1)

### Acemoglu、Mühlbach、Scott · 美国年龄友好职业指数

美国 occ1990dd 职业组。1990、2020 年比较。原论文表 2 提供两端的职业和排名。后续附录记载曾向原作者取得 299 类文件；尚未确认可公开下载的完整逐码分数。 [来源 1](https://doi.org/10.1016/j.jeoa.2022.100416) · [来源 2](https://back.nber.org/appendix/w33813/AFI_Appendix%20051025.pdf)

### Hout、Smith、Marsden · GSS 职业声望与社会经济地位

美国 Census 2010 四位职业码。2012 年 GSS。NORC 公开 PRESTG10 和 SEI10 补充文件，涵盖 539 个职业；保留两个构念各自分数。 [来源 1](https://gss.norc.org/content/dam/gss/get-documentation/pdf/reports/methodological-reports/MR124.pdf) · [来源 2](https://gss.norc.org/content/dam/gss/get-documentation/pdf/other/PRESTG10SEI10_supplement.zip)

### 美国人口普查局 · ACS 职业人口构成与收入

Census 2018 四位码×年。2019、2024。随附两期各 565 个职业的全国汇总与配对 90% 误差范围。 [来源 1](https://www.census.gov/data/tables/time-series/demo/industry-occupation/acs-tables.html)

仓库数据见 [acs_2019_2024.csv](../data/labor/acs_2019_2024.csv)。

### 美国劳动统计局 · OEWS 工资与就业预测

OEWS 发布码；National Employment Matrix 发布码。2025 年 5 月工资与岗位，2025–2035 年就业预测。随附两表；分别覆盖 830 与 831 个发布职业。 [来源 1](https://www.bls.gov/oes/tables.htm) · [来源 2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.htm)

仓库数据见 [oews_2025.csv](../data/labor/oews_2025.csv)、[employment_projections_2025_2035.csv](../data/labor/employment_projections_2025_2035.csv)。

### 美国劳动统计局 · ORS 排班、远程许可与自主性

SOC 2018 六位×工作条件。2025 参考年；2026 年 1 月发布。随附 226 个职业的七项工作条件，保留点估计和原始单侧界限。 [来源 1](https://www.bls.gov/news.release/archives/ors_01162026.htm)

仓库数据见 [ors_2025.csv](../data/labor/ors_2025.csv)。

### Institute for Justice · 美国职业执照门槛

作者定义的工种名称；全国表汇总各辖区。2020 年 2 月至 2022 年 3 月收集；第三版 2022。公开表 4 覆盖 102 类，列执照辖区数、教育经验天数、费用和考试数。作者另列勘误，严格复现须注明版本。 [来源 1](https://ij.org/report/license-to-work-3/report/results/ranking-burdens-by-occupation/) · [来源 2](https://ij.org/report/license-to-work-3/ltw3-data/)

### O*NET 历史版 · 现场要求、排班和照料活动

O*NET 24.1 职业×工作情境或工作活动×量表。2019 年 11 月发布，各职业采集时间不同。历史库公开，含身体接近、疾病接触、与人接触、排班、典型工时和工作中照料他人。按具体条目、量表与类别抽取。 [来源 1](https://www.onetcenter.org/db_releases.html)

### Webb 与 Brynjolfsson 等 · 专利暴露和机器学习适用性

美国职业×年，比较数据含职业码。后续比较文件的 2019 切片。Webb 软件、机器人、AI 专利暴露和 SML 四项可从后续作者公开的比较表回查；引用时注明版本。 [来源 1](https://www.michaelwebb.co/webb_ai.pdf) · [来源 2](https://www.openicpsr.org/openicpsr/project/114436/version/V1/view) · [来源 3](https://github.com/openai/GPTs-are-GPTs/blob/main/data/autoScores.csv)

### Cortés、Pan · 高学历就业者的职业组超长工时

作者自定义 20 个跨国职业组。2017 发表，18 国及 15 年样本。期刊附表提供宽职业组平均值与标准差；未确认各国逐年细码分数。 [来源 1](https://doi.org/10.1257/aer.p20171064) · [来源 2](https://www.aeaweb.org/content/file?id=4338)
