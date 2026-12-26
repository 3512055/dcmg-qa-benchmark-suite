# 4 周学习与交付计划（软件测试 / 自动化测试 / 大模型测试）

## Week 1：巩固 Python 断言引擎与 Pytest 单元测试
- [ ] 阅读并跑通 `agent_eval/verifier_template.py` 与 `agent_eval/test_verifier_template.py`。
- [ ] 掌握面试高频追问：为什么会出现 **Flaky Test（假阴性）**？退避轮询重试的参数怎么定？
- [ ] 掌握双重字段定位思路：为什么只按 `type == "select"` 会抓错列，如何用“字段名关键词 + 类型”消除误判。

## Week 2：沉淀 L3~L5 对抗性评测任务模板
- [ ] 在 `agent_eval/benchmarks/` 中补充 3 个脱敏任务模板（规则 Override、占位行 `INIT-000` 防误删、精确匹配含特殊符号）。
- [ ] 整理一份 `Execution Trace` 归因表：区分“模型能力缺陷”与“题设/断言过严”。

## Week 3：补齐模型质量门禁与开源评测框架认知
- [ ] 将 `model_qa/` 的契约测试与 Fuzzing 思想扩展到真实 XML-to-YOLO 转换样例。
- [ ] 在 `notes/` 中对比 **自研 `verify.py` 规则断言** 与 **RAGAS（Faithfulness） / DeepEval / Promptfoo / LLM-as-a-Judge** 的适用边界。

## Week 4：CI 自动化与面试闭环
- [ ] 添加 GitHub Actions workflow（`.github/workflows/ci.yml`），实现每次 push 自动执行 `pytest`。
- [ ] 在 `README.md` 补充真实通过率/耗时数据与 CI 绿标。
