# 4 周学习与交付计划（软件测试 / 自动化测试 / 大模型测试 · 融合视频 4/5 稳定性保障）

## Week 1：巩固 Python 断言引擎与 Pytest 单元测试
- [ ] 阅读并跑通 `agent_eval/verifier_template.py` 与 `agent_eval/test_verifier_template.py`（当前已通过 `9 passed`）。
- [ ] 掌握面试高频追问：为什么会出现 **Flaky Test（假阴性）**？退避轮询重试的参数怎么定？
- [ ] 掌握双重字段定位思路：为什么只按 `type == "select"` 会抓错列，如何用“字段名关键词 + 类型”消除误判。

## Week 2：沉淀 L3~L5 对抗性评测任务模板
- [ ] 在 `agent_eval/benchmarks/` 中补充 3 个脱敏任务模板（规则 Override、占位行 `INIT-000` 防误删、精确匹配含特殊符号）。
- [ ] 整理一份 `Execution Trace` 归因表：区分“模型能力缺陷”与“题设/断言过严”。

## Week 3：融合视频 4 & 5 —— 高并发稳定性与发布门禁测试
- [ ] **并发防超卖与缓存穿透自动化验证**：对 `dcmg-inference-service` 编写并发压测用例，自动断言超卖数 = 0、穿透空请求不击穿 DB。
- [ ] **优雅停机与灰度验证用例**：在 `SIGTERM` 滚动重启期间持续发请求，断言在途请求失败率 = 0%；验证 Nginx 5% 灰度路由与回滚后错误率恢复。
- [ ] 在 `notes/` 中对比自研 `verify.py` 与 **RAGAS（Faithfulness） / DeepEval / Promptfoo / LLM-as-a-Judge** 的适用边界。

## Week 4：CI 门禁自动化与面试闭环（视频 5 上线第一道门禁）
- [ ] 添加 GitHub Actions workflow（`.github/workflows/ci.yml`），并配置主分支保护规则（PR 必须通过 `pytest` 才允许合并）。
- [ ] 在 `README.md` 补充真实通过率/耗时数据与 CI 绿标。
