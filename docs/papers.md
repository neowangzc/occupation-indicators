# 论文来源与版本核对

[论文来源清单](../catalog/papers.jsonl)用 55 条记录覆盖 53 项研究。Del Rio-Chanona 等分别列出期刊版和预印本，IBS 国家常规任务强度分别列出调查估计和模型预测的工作论文。其中 14 份留档 PDF 可直接在[随包论文](../papers/README.md)阅读，均附 CC BY 4.0 许可依据及署名。用 `study_id` 可连接[研究登记](../catalog/studies.jsonl)。

| 字段 | 如何使用 |
| --- | --- |
| `title`、`version_zh`、`material_role` | 对应具体文献及版本。CAMSIS 的相关会议文献与 Ganzeboom 的同年技术稿标为 `related_method`。ESeC 用户指南标为 `user_guide`。 |
| `landing_url` | 出版物、机构库或对应研究的公开入口。此页可能指向正式发表版本；`version_zh` 给出留档版本。 |
| `pdf_url`、`pdf_url_basis` | PDF 入口和依据。来源包括下载记录、版本来源记录、出版商或仓储全文及从留档首页确定的 arXiv 版本号。空值表示未确认公开稳定的 PDF 直链。 |
| `archive_status`、`archive_sha256`、`hash_scope` | `archived` 表示编目时核对了该留档 PDF 的 SHA-256。`archived_pdf_only` 仅对当时留档的字节有效。Quinn 等的 PDF 由 PMC 网页重排，单独标为 `reflowed_archive_pdf`。 |
| `included_pdf_path`、`included_pdf_license`、`included_pdf_license_url` | 随包文件相对仓库根目录的路径、许可证标识及许可链接。 |
| `included_pdf_attribution`、`included_pdf_evidence_zh` | 随包文件的署名、来源及其内部版权声明所在页。 |
| `note_zh` | 特定材料缺口和版本差异。例如 HOP 的出版商链接已经更新为正式分页版本。 |

可用 `shasum -a 256 文件名.pdf`（macOS）或 `sha256sum 文件名.pdf`（Linux）与留档指纹作比较。封面、元数据或排版变化都会改变结果。来源链接按已记录的获取证据保留，当前响应和访问条件随提供方变化；下载和再分发权限须依来源页面的授权判断。
