# 客服问答模型版本回归评测系统

读取基线版与候选版的问答评测导出记录，为每道题生成版本对照结果。开发人员可从退化、调用失败或漏测的题号找到两次运行记录，决定重跑哪些用例。

## 找出新版退化和漏测的题目

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/portfolio-model-release-evaluation
python compare_runs.py
```

回放密码重置和物流查询两题。密码重置在新版先超时，重跑后较基线从 1 分降到 0 分，报告指向重跑记录。物流查询仅有基线记录，被列为漏测。

## 实现与文档

- [查看核心源码 · compare_runs.py](project-extensions/portfolio-model-release-evaluation/compare_runs.py)
- [评估控制台](web) · [后台任务](worker) · [数据模型与公共组件](packages)
- [接口、输入格式与示例](project-extensions/portfolio-model-release-evaluation/IMPLEMENTATION.md)

## 开源组件与许可

Langfuse 提供问答评测与运行追踪。此处收录社区版代码。 [Langfuse 固定版本](https://github.com/langfuse/langfuse/tree/97d34227406e8dc2631557deab449a4032a1762c) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
