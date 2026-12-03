---
name: industrial-design-portfolio
description: 工业设计/产品设计作品集的评审诊断与从零搭建指导。当用户需要：(1) 评审复盘已有作品集（PPT/PDF/图片），找优点、缺口、对照名校或大厂标准输出补页清单；(2) 从零规划作品集的项目结构、调研推演、版面排版与交付；(3) 查找顶尖院校与大厂认可的作品集案例参考时使用。默认侧重求职大厂：落地性、工程细节、岗位匹配与成果数据；也可迁移到保研复试、留学、学科竞赛场景。
---

# 工业设计作品集：评审与搭建

## Overview

支持两条主线：**评审已有作品集**（诊断优点与缺口、给补页清单）和**指导从零搭建**（项目规划、叙事结构、版面与交付）。默认面向求职大厂，强调可制造性、工程细节、岗位匹配与成果数据。

## DSH 运行环境

- 本 skill 安装在 `~/.dsh/skills/industrial-design-portfolio/`，`references/` 与 `scripts/` 均相对本文件所在目录解析。
- `scripts/extract_pptx.py` 只用 Python 标准库，不需要安装 `python-pptx` 等依赖。
- DSH 终端里 `python` 不一定在 PATH。先调用 `load_workspace_dependencies`，用返回的 `python` 绝对路径执行；PowerShell 示例：

  ```powershell
  & "<python>" "<skill-dir>\scripts\extract_pptx.py" "<file.pptx>" --json
  ```

- 如果会话提供 `pptwise` 工具，生成 PPTX 成稿时优先用它；否则再用 `office-pptx` 的 python-pptx 流程。无论用哪种，先完成本 skill 的项目规划与逐页大纲。

## 模式判定

先判断用户意图，再进入对应流程；两者同时出现时，先评审诊断，再给搭建/补页方案。

- 用户带来已有 PPT/PDF/图片并要求「看看怎么样、优缺点、怎么改」→ 模式 A 评审。
- 用户要求「帮我做/规划一份作品集、项目怎么排、页面怎么放」→ 模式 B 搭建。
- 用户要「参考案例、别人怎么做的、名校作品」→ 读取案例库，必要时联网补充最新链接。

## 模式 A：评审诊断

1. 若是 `.pptx`，先运行脚本提取全文与媒体清单：
   ```bash
   python "<skill-dir>/scripts/extract_pptx.py" "<file.pptx>" --json
   ```
   PDF/图片稿则逐页阅读。抽看封面、效果图、爆炸图、调研与仿真等关键大图，不只看文字。
2. 按 `references/review-checklist.md` 的维度逐项核对：流程完整性、调研证据、工程落地、广度、理论挂靠、视觉，以及迭代过程、实物证据、成果收尾、角色说明、版面与交付规格。
3. 输出三段：整体判断 → 优点（附页码/内容依据）→ 缺口与补页清单（按优先级，写清缺什么、为什么、补哪页放什么）。
4. 区分已确认事实、经验推测与未验证项；稿中没有的问题不要硬套样例。

## 模式 B：从零搭建

1. 明确目标场景与岗位方向（大厂 / 复试 / 留学 / 竞赛）、项目数量、交付格式；信息不足时先问清再规划。
2. 按 `references/portfolio-structure.md` 执行：定位选材 → 单项目 9 步叙事线 → 版面规范 → 证据清单 → 工具链 → 交付规格。
3. 先给文字版项目规划与逐页大纲、补页清单；用户明确要求成稿时，再按 PPT/PDF 流程生成文件，沿用该骨架与版面规范。
4. 投递前对照 `portfolio-structure.md` 第 7 节的大厂核对清单逐项检查。

## 案例与标准参考

- 国内外院校官方作品、毕业展链接、平台与评审标准，见 `references/schools-and-cases.md`。
- 需要最新案例或链接失效时，再联网检索；检索时优先院校官网毕业展页与 Behance 高赞 case study。

## 产出规则

- 默认产出文字诊断、规划方案与清单，不擅自生成文件或图片。
- 生成成稿前，确认目标岗位、项目数量、版式比例与体积要求；PDF 网申通常 ≤20MB，前 6 页讲清核心论点。
- 所有数据与结论需可追溯；团队项目标明个人贡献；不把网图/AI 图当作自有产出。

## Resources

- `scripts/extract_pptx.py`：提取 `.pptx` 每页文本、图片数与媒体体积清单（纯标准库，无需 python-pptx）。
- `references/review-checklist.md`：评审维度、缺口诊断、大厂关注点与输出格式。
- `references/portfolio-structure.md`：选材、9 步叙事线、版面规范、证据清单、工具链、交付规格与核对清单。
- `references/schools-and-cases.md`：固化的院校/平台链接、评审标准要点与案例拆解方法。
