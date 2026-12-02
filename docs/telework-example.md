# 把作者的居家办公分类连接到现行 O*NET-SOC

Dingel 与 Neiman 用旧版 O*NET 数据将职业分为“全部工作可在家完成”与“无法全部在家完成”。仓内[旧码表](../data/research/onet2010_dingel_neiman.csv)有 968 个作者评分，对齐目标是 O*NET-SOC 2019 名录中的 1,016 个细职业。原始评分和资料构造见[作者复现库](https://github.com/jdingel/DingelNeiman-workathome)。

从每一个**目标职业**反查 2010 版的全部前身。如果所有前身都有分数且数值相同，就写入这个共同值。按此规则可给 845 个目标职业赋值。其余 171 个中，164 个至少有一个前身缺分，4 个没有旧码前身，3 个的前身分数互相冲突。[官方版本对应](../data/crosswalks/onet2010_to_onet2019.csv) · [现行对齐结果](../data/research/onet31_dingel_neiman.csv)

在仓库根目录运行下例即可用随附表复核。代码保留所有目标职业，并按字符串原样读取作者的 0 和 1。

```python
import csv
from collections import defaultdict

def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))

original = {
    row["onet_soc_code"]: row["dn_teleworkable"]
    for row in read_rows("data/research/onet2010_dingel_neiman.csv")
}
predecessors = defaultdict(set)
for row in read_rows("data/crosswalks/onet2010_to_onet2019.csv"):
    predecessors[row["O*NET-SOC 2019 Code"]].add(row["O*NET-SOC 2010 Code"])

aligned = {}
for row in read_rows("data/onet/occupation_data.csv"):
    code = row["O*NET-SOC Code"]
    values = {original.get(old_code, "") for old_code in predecessors[code]}
    aligned[code] = next(iter(values)) if len(values) == 1 and "" not in values else ""

print(len(aligned), sum(value != "" for value in aligned.values()))  # 1016 845
```

这些数值描述美国职业任务。若应用于英国调查，调查职业变量的版本、ISCO 或 UK SOC 路线的选择又会引入一层映射。具体研究可能采用代表职业、候选一致或分步平均，各自得到的职业覆盖和暴露含义应分别报告。[跨国转换指南](crosswalks.md) · [Cowan 与 Spearing 等应用](supplements.md)
