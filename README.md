# 客服问答模型的逐题发布评测

客服助手换了提示词或模型之后，发布评审需要知道哪道题退化、哪道题还缺一次有效对照。Langfuse 的实验和追踪功能记录问答调用与评分。本仓库的离线比较器接收基线版、候选版两份整理后的 JSONL，每题交付一个状态和两侧的 trace ID，便于评审人员找到对应调用。

## 超时后重跑，哪条记录算数

两份输入分别按 `case_id` 建索引。同一份文件中的重跑须按记录顺序排列，最后一条覆盖之前的尝试。程序取两份题号的并集逐题比较，一侧缺题记为 `missing`，候选调用失败保留 `timeout` 或 `error`。两侧成功时才比较有限数值评分，下降记为 `regressed`。基线失败而候选成功则记为 `recovered`。

| 内置题目 | 基线版 | 候选版 | 输出 |
| --- | --- | --- | --- |
| `password-reset` | 1 分，`old` | `attempt-1` 超时后重跑，`retry` 得 0 分 | `regressed`，保留 `old` 与 `retry` |
| `shipment` | 1 分，`old-2` | 缺记录 | `missing`，候选 trace 为 `null` |

## 重现这次评审

在仓库根目录使用 Python 3.11 或更高版本运行。内置回归断言核对上表中的两个状态和候选 trace，终端以 JSON 输出两行对照记录。

```sh
python project-extensions/portfolio-model-release-evaluation/compare_runs.py
```

复核已留存的实验时，依次传入基线和候选文件路径。每个非空行提供 `case_id`、`status`、`trace_id`，成功记录还须提供 `score`。这一步只消费实验结果，无需重新调用模型。
