# O*NET® 31.0 数据来源与使用说明

本项目使用美国劳工部就业与培训管理局（U.S. Department of Labor, Employment and Training Administration，USDOL/ETA）的 O*NET® 31.0 Database，版本发布于 2026 年 8 月，由 National Center for O*NET Development 开发。数据采用知识共享署名 4.0 国际许可（CC BY 4.0）；O*NET® 是 USDOL/ETA 的商标。[数据库主页](https://www.onetcenter.org/database.html) · [官方许可声明](https://www.onetcenter.org/license_db.html) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## 选取与改动

- `data/onet/occupation_data.csv` 和 `data/onet/abilities.csv` 分别逐字节复制自官方 CSV 压缩包中的同名文件。职业主表有 1,016 个唯一职业代码。能力表保留全部 15 列，包括原始小数位、标准误、置信区间、建议抑制标记、相关性标记、日期及来源。
- `data/onet/table_fields.csv` 是项目生成的目录。每行记录一个字段，四列依次为官方文件名、数据行数（不含表头）、从 1 开始的原始列序和官方字段名。同一张表的行数随字段重复。31.0 压缩包共 45 张 CSV 表，合计 330 条字段记录。[31.0 CSV 数据字典](https://www.onetcenter.org/dictionary/31.0/csv/)
- 本项目编写了中文说明，选取了上述两表，并生成字段目录。USDOL/ETA 未批准、背书或测试这些整理工作。再分发时请注明原始机构、数据库版本、许可链接及后续改动。[官方署名指引](https://www.onetcenter.org/license_db.html)

## 使用能力评分

按文本型职业代码 `O*NET-SOC Code` 连接职业主表。能力表的一条记录对应职业代码、能力 `Element ID` 与量表 `Scale ID` 的组合。910 个职业各有 52 项能力，每项含重要性（IM，1–5）及水平（LV，0–7），共 94,640 行。其余 106 个职业代码在能力表中缺少记录。分析时请按量表分别取值，保留 `Recommend Suppress` 和 `Not Relevant` 的原值，按数据字典区分空值和 N。[能力表官方字典](https://www.onetcenter.org/dictionary/31.0/csv/abilities.html)

## 重建与校验

在项目根目录运行以下命令，将完整 ZIP 保存到 `data/local/` 并重建公开表。有原始 ZIP 时可追加 `--zip 文件路径`。脚本使用 Python 标准库，按版本固定的地址下载，以本项目保存的原包 SHA-256 校验完整字节，随后仅按预设文件名写出公开表。[官方 31.0 CSV ZIP](https://www.onetcenter.org/dl_files/database/db_31_0_csv.zip)

```sh
python3 scripts/fetch_onet.py --export-dir data/onet
```

原包 SHA-256 为 `55033fc68b4c13ec23e7f74dc6378660f6e854e75d55d6e333ae0a761d3987cd`。

## 许可适用范围

数据库许可涵盖官方声明列出的数据库、历史版本和西班牙语资源页面的可下载文件。Career Exploration Tools（包括 Interest Profiler 和 Work Importance Locator）适用专门的工具许可；Resource Center 网页上的其他内容另有网站许可。引用本项目收录的其他来源时，请查阅各自的授权条件。[许可适用范围与例外](https://www.onetcenter.org/license_db.html)
