# 随仓研究分数表

以下为可在本仓直接打开的 27 张 CSV，来自 14 项正式目录研究及补充专题 DAIOE。每行的字段数只计算登记的研究字段。量尺、版本、缺失值覆盖、转换和许可请逐列查阅[研究字段清单](../data/research/fields.csv)与[来源及署名说明](research-data-notices.md)。

## O*NET-SOC 2019

| 表 | 研究来源 | 原表连接键 | 行数 | 字段数 |
|---|---|---|---:|---:|
| [onet31.csv](../data/research/onet31.csv) | Eloundou et al. (2024)、Gmyrek et al. (2025)、Kroll (2011 / 2015 更新)、Sostero et al. (2020/2023) | `onet_soc_code` | 1,016 | 14 |
| [onet31_bisello.csv](../data/research/onet31_bisello.csv) | Bisello et al. (2021) | `onet_soc_code` | 1,016 | 40 |
| [onet31_choi_marinescu.csv](../data/research/onet31_choi_marinescu.csv) | Choi & Marinescu (2024) | `onet_soc_code` | 1,016 | 2 |
| [onet31_dingel_neiman.csv](../data/research/onet31_dingel_neiman.csv) | Dingel & Neiman (2020) | `onet_soc_code` | 1,016 | 1 |
| [onet31_koren_peto.csv](../data/research/onet31_koren_peto.csv) | Koren & Pető (2020) | `onet_soc_code` | 1,016 | 3 |
| [onet31_matysiak.csv](../data/research/onet31_matysiak.csv) | Matysiak, Hardy & van der Velde (2024/2025) | `onet_soc_code` | 1,016 | 14 |
| [onet31_yanik.csv](../data/research/onet31_yanik.csv) | Yanik et al. (2022/2023) | `onet_soc_code` | 1,016 | 7 |

## 原生 ISCO

| 表 | 研究来源 | 原表连接键 | 行数 | 字段数 |
|---|---|---|---:|---:|
| [isco08_2d.csv](../data/research/isco08_2d.csv) | Kroll (2011 / 2015 更新) | `code` | 41 | 5 |
| [isco08_2d_bisello.csv](../data/research/isco08_2d_bisello.csv) | Bisello et al. (2021) | `code` | 40 | 40 |
| [isco08_3d.csv](../data/research/isco08_3d.csv) | Kroll (2011 / 2015 更新)、Sostero et al. (2020/2023) | `code` | 125 | 7 |
| [isco08_3d_matysiak.csv](../data/research/isco08_3d_matysiak.csv) | Matysiak, Hardy & van der Velde (2024/2025) | `code` | 125 | 8 |
| [isco08_4d.csv](../data/research/isco08_4d.csv) | Deyaert 等（2017）、Gmyrek et al. (2025)、Kroll (2011 / 2015 更新) | `code` | 436 | 13 |
| [isco08_4d_covid_by_country_sector.csv](../data/research/isco08_4d_covid_by_country_sector.csv) | Oude Hengel 等（2022） | `country` + `code` + `sector` | 1,476 | 8 |
| [isco08_4d_matysiak.csv](../data/research/isco08_4d_matysiak.csv) | Matysiak, Hardy & van der Velde (2024/2025) | `code` | 426 | 6 |
| [isco88_2d.csv](../data/research/isco88_2d.csv) | Kroll (2011 / 2015 更新) | `code` | 29 | 9 |
| [isco88_3d.csv](../data/research/isco88_3d.csv) | Kroll (2011 / 2015 更新) | `code` | 114 | 9 |
| [isco88_3d_basinas_1997.csv](../data/research/isco88_3d_basinas_1997.csv) | Basinas 等（2023） | `code` | 3 | 19 |
| [isco88_3d_matysiak.csv](../data/research/isco88_3d_matysiak.csv) | Matysiak, Hardy & van der Velde (2024/2025) | `code` | 114 | 8 |
| [isco88_4d.csv](../data/research/isco88_4d.csv) | Kroll (2011 / 2015 更新) | `code` | 319 | 9 |
| [isco88_4d_basinas_1997.csv](../data/research/isco88_4d_basinas_1997.csv) | Basinas 等（2023） | `code` | 15 | 19 |

## 其他来源体系

| 表 | 研究来源 | 原表连接键 | 行数 | 字段数 |
|---|---|---|---:|---:|
| [onet2010_dingel_neiman.csv](../data/research/onet2010_dingel_neiman.csv) | Dingel & Neiman (2020) | `onet_soc_code` | 968 | 1 |
| [soc2010_daioe_by_year.csv](../data/research/soc2010_daioe_by_year.csv) | Engberg et al. (2026) | `code` + `year` | 10,808 | 4 |
| [soc2010_koren_peto.csv](../data/research/soc2010_koren_peto.csv) | Koren & Pető (2020) | `code` | 764 | 3 |
| [soc2010_yanik.csv](../data/research/soc2010_yanik.csv) | Yanik et al. (2022/2023) | `code` | 774 | 8 |
| [soc_choi_marinescu_2019.csv](../data/research/soc_choi_marinescu_2019.csv) | Choi & Marinescu (2024) | `code` | 833 | 5 |
| [uksoc2000_ons_green.csv](../data/research/uksoc2000_ons_green.csv) | 英国 ONS (2022) | `code` + `year` | 5,295 | 1 |
| [uksoc2010_ons_green.csv](../data/research/uksoc2010_ons_green.csv) | 英国 ONS (2022) | `code` + `year` | 3,321 | 1 |

