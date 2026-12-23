# `simple-peer` — 非阻塞单轮学术稿件系统审阅与同行评审 Skill

面向研究论文与综述稿件的 **单轮、非阻塞** 系统审阅 Skill：在一次完整执行中自动串联机械一致性扫描、高风险参考文献抽检、图表视觉论证审计、R2+ 修改回归校验、正式同行评审意见书以及按 `P0–P3` 排序的可执行修改清单。

## 核心特性

- **零阻塞立即执行**：只要提供稿件正文或文件路径，直接跑完 5 阶段流水线，不在中途反复追问或停顿。
- **自动识别审稿轮次**：
  - **R1 模式（初审）**：首次评估稿件。
  - **R2+ 模式（复审 / 回归校验）**：检测到历史审稿上下文或同时提供 `V1`/`V2` 稿件时自动开启改动台账与回归检查。
- **双语交付规范**：
  - 第一部分（系统性审阅报告）与第三部分（可执行修改清单）默认输出**中文**；
  - 第二部分（同行评审意见书）默认与**稿件投稿语言**一致（英文 SCI 稿件输出英文审稿意见，中文稿件输出中文）。
- **确定性本地辅助脚本（`scripts/quick_audit.py`）**：仅依赖 Python 3 标准库、只读、零网络调用，输出字数统计、参考文献首次出现顺序与缺号检测、全大写标题/连字符页码/缺 DOI 预印本检查、美英拼写漂移、超长句（>55 词）与对仗句式密度。

## 5 阶段流水线

1. **Stage 1 — 机械与一致性全量扫描**：运行 `scripts/quick_audit.py`，并按 `references/audit-checklists.md` 核查跨节数字与时间窗一致性、文献顺序、术语/缩略语、拼写体例、参考文献卫生及冗余/行文节奏。
2. **Stage 2 — 高风险参考文献核验**：抽取 8–16 条高风险引文（核心论点、精确数字/效应量/时间窗、反直觉结论、近两年文献或预印本、否定性声明），按 `VERIFIED` / `MINOR_DRIFT` / `MAJOR_MISMATCH` / `UNVERIFIABLE` 四级标准核验，严禁编造 PMID/DOI。
3. **Stage 3 — 图表视觉论证审计**：排查图文事实矛盾、无数据编码的装饰性元素及表头与行内容错配，给出 `APPROVE` / `APPROVE_WITH_CHANGES` / `REDESIGN` 判定。
4. **Stage 4 — R2+ 改动与回归校验（复审自动启用）**：构建 `V(n-1) → V(n)` 改动核对台账，排查重编号或删改引发的交叉引用回归问题。
5. **Stage 5 — 统一三段式交付**：
   - **第一部分：系统性审阅报告（Editorial & Technical Audit）**（含 7 维度评分表）
   - **第二部分：同行评审意见书（Formal Peer Review Report）**（Recommendation + Summary + Major/Minor Comments）
   - **第三部分：可执行修改清单（Actionable Revision Checklist）**（`P0` → `P3` 复选框清单，含精准定位、具体修改动作与验收标准）

## 目录结构

```text
simple-peer/
├── SKILL.md                      # Skill 定义与 5 阶段执行协议
├── README.md                     # 使用说明
├── .gitignore                    # 屏蔽缓存、稿件与敏感文件
├── references/
│   └── audit-checklists.md       # 审阅维度清单、核验分级与输出模板
└── scripts/
    └── quick_audit.py            # 纯标准库只读机械扫描脚本
```

## 快速安装

克隆到对应 Agent 的全局 skills 目录即可生效：

```bash
# Antigravity / Gemini
git clone https://github.com/zhangtongtongtech/simple-peer.git ~/.gemini/config/skills/simple-peer

# Claude Code
git clone https://github.com/zhangtongtongtech/simple-peer.git ~/.claude/skills/simple-peer

# Codex
git clone https://github.com/zhangtongtongtech/simple-peer.git ~/.codex/skills/simple-peer
```

## 使用方式

### 在 Agent 中触发

在对话中调用 `/simple-peer` 或直接提出审稿请求，并附上稿件正文或文件路径：

```text
/simple-peer 请审阅 /path/to/manuscript.md
```

### 独立运行机械扫描脚本

```bash
# 扫描 Markdown / 纯文本稿件
python3 scripts/quick_audit.py /path/to/manuscript.md

# 从标准输入读取并输出 JSON
cat manuscript.md | python3 scripts/quick_audit.py --json -
```

## 环境依赖

- `scripts/quick_audit.py` 仅依赖系统自带的 **Python 3** 标准库，无需安装第三方包。
