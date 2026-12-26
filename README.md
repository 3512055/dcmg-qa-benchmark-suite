# dcmg-qa-benchmark-suite

> **职业定位**：软件测试 / 自动化测试 / 大模型（LLM Agent）测试工程师（Python 主栈）
> **核心理念**：面向非确定性 AI 系统（LLM Agent 与多模态检测模型），用**确定性契约测试、边界值 Fuzzing 与退避重试断言引擎**消除“人工点点点”与假阴性（Flaky Test）。

---

## 为什么需要这个仓库（前置背景 → 工程机制 → 预期指标）

- **背景痛点**：大模型 Agent 的工具调用（Function Calling）和深度学习推理输出都存在非确定性与隐蔽边界失效——纯正则解析 Markdown 表格容易误判，模型改一行代码后可能出现标签越界或 FP16 数值崩溃（`NaN`/`Inf`）。
- **核心机制**：
  1. **`agent_eval/`（来自 LLM Agent 评测实践）**：基于 MCP（Model Context Protocol）与 Playwright 场景设计 L3~L5 对抗性任务模板，封装带**退避轮询重试**、**浮点容差（`abs(a - b) < 0.02`）**、**严格财务舍入（`round(x, 2)`）**与**属性名 + 类型双重字段定位**的 Python 断言引擎。
  2. **`model_qa/`（来自 DCMG-Net 论文工程化）**：针对 LLVIP / DroneVehicle 数据集编写归一化坐标 `[0, 1]` 与成对完整性契约校验；针对极暗退化（`< 0.02`）与高光饱和（`255`）输入执行 FP16 数值稳定性 Fuzzing 断言（特征方差下界 `σ² ≥ 0.08`）。
  3. **`e2e_security/`（融合安全竞赛对抗思维）**：规划针对 Web Studio 的 Playwright E2E 回归测试，以及合法本地靶场环境下的 API 边界值与越权校验基线。
- **边界与合规**：本仓库仅包含通用评测模板、本地合成数据测试与脱敏方法论，**不含任何真实未授权目标、企业内部密钥或私有数据**。

---

## 目录结构

```text
dcmg-qa-benchmark-suite/
├── README.md
├── LEARNING_PLAN.md
├── .env.example
├── .gitignore
├── agent_eval/
│   ├── benchmarks/
│   │   └── README.md             # L3~L5 任务包规范（description.md / meta.json / verify.py）
│   ├── verifier_template.py      # 通用自动化断言与重试引擎（无外部重依赖）
│   └── test_verifier_template.py # 验证引擎自身的单元测试（防 False Negative）
├── model_qa/
│   ├── test_data_contract.py     # 多模态成对数据契约校验
│   └── test_fp16_fuzzing.py      # 极暗/过曝/NaN 边界稳定性 Fuzzing 测试
├── e2e_security/
│   └── README.md                 # Playwright E2E 与接口安全测试基线
└── notes/
    └── README.md                 # Badcase 归因、RAGAS/DeepEval 对比与面试高频问答
```

---

## 本地快速验证

```bash
pip install pytest
pytest -v
```

---

## 对应岗位 JD 映射

| JD 关键词 | 本仓库对应证据 |
| :--- | :--- |
| LLM Agent / Function Calling 评测 | `agent_eval/benchmarks/`、`agent_eval/verifier_template.py` |
| Python 自动化测试与 Pytest 断言 | `agent_eval/test_verifier_template.py`、`model_qa/` |
| 边界值测试 / 稳定性 Fuzzing / 防幻觉 | `model_qa/test_fp16_fuzzing.py`、`agent_eval/benchmarks/` |
| E2E 自动化与安全测试思维 | `e2e_security/`、`notes/` |
