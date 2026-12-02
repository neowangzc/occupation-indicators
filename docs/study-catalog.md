# 研究与字段目录

[研究登记](../catalog/studies.jsonl)与[字段登记](../catalog/fields.jsonl)均为 UTF-8 JSON Lines，每行一个对象。按区分大小写的 `study_id` 连接两份目录。`field_id` 在两套字典中全局唯一，同名变量可能出现在不同职业分类版本或位数中。

## 查找研究及原始材料

研究登记给出作者年份、标题、主题、指标、原职业编码、粒度、方法和版本说明。每项的 `data_source_urls` 指向原始分数、可复算输入或载有数据的报告、论文入口；入口可能需要从附录或附件继续查找。`paper_urls` 提供文章、工作稿、报告或相关方法文献入口。`paper_status_zh` 与 `paper_version_zh` 记录编目时实际取得材料的状态和版本。网页可访问性和下载许可需依提供者当前说明判断。`source_material_status` 的值 `score_or_reconstruction_input_documented` 表示编目时确认有分数或复算输入。`onet_field_count` 与 `isco_native_field_count` 可用于选择有对应编码字段的研究。

`included_score_tables` 指向本仓随附的分数 CSV。空列表表示本仓为该项提供指标、对齐方法和来源索引。

## 解读字段覆盖

- `collection=onet31` 对应 O*NET 31.0 的 1,016 个目标职业。`source_variable` 和 `source_join_key` 标识原字段和连接键。`unit_or_scale_zh`、`applicability_zh`、`alignment_rule_zh` 记录量尺、适用条件和实际连接规则。测量参考年、目标分类版本和发表年份应分别解读。
- `collection=isco_native` 对应所列 ISCO 版本与 `code_digits` 位数。代码作为文本使用以保留前导零。`qualifier_column` 与 `qualifier_value` 保留来源表对国家或就业身份等条件的限定。字段意义或研究版本说明载有资料明确的参考年份。ISCO-88(COM) 为欧洲共同体变体。
- `nonmissing_count`、`missing_count`、`total_count` 按各自表内的目标职业或来源职业组计算，真正的零值计入非缺失。某些来源仅列选定职业，缺失职业的含义取决于相应研究规则。原生字段的总组数是该宽表中的组数。
- ISCO 字段仅在源字典记录的目标列名与 418 个 O*NET 字段中的同研究列完全吻合时填入 `aligned_field_id`。453 项中有 249 项符合。另有 195 项的原字典记录了目标列名，但该列名未能在此目录中建立同名关联；9 项没有记录目标列名。原字典给出的列名和覆盖数分别保存于 `source_dictionary_onet_name` 与 `source_dictionary_onet_nonmissing`。关联为空时应查对应研究，不应自动使用近似列名。
