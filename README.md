# industrial-design-portfolio-dsh

适配 **DeepSeek Harness (DSH)** 的工业设计 / 产品设计作品集 Skill：评审诊断 + 从零搭建，默认侧重求职大厂（落地性、工程细节、岗位匹配、成果数据），可迁移到保研复试、留学、学科竞赛。

> 本仓库为 DSH 环境适配版；通用版见姊妹仓库 `industrial-design-portfolio`。两者 `references/` 与 `scripts/` 一致，差异仅在 `SKILL.md` 的 DSH 运行环境说明。

## 两种模式

- **评审模式**：读入已有 PPT/PDF/图片作品集，按清单核对流程完整性、调研证据、工程落地、迭代过程、实物证据、成果收尾等，输出整体判断 + 优点（带依据）+ 缺口补页清单。
- **搭建模式**：从定位选材、单项目 9 步叙事线、版面规范、证据清单到交付规格，输出项目规划与逐页大纲；确认后再生成成稿。

## 目录结构

```
industrial-design-portfolio/
├── SKILL.md                          # 主入口（含 DSH 运行环境说明）
├── scripts/
│   └── extract_pptx.py               # 提取 .pptx 每页文本/图片数/媒体体积（纯标准库）
└── references/
    ├── review-checklist.md           # 评审维度、缺口诊断、大厂关注点、输出格式
    ├── portfolio-structure.md        # 选材、9 步叙事线、版面规范、证据清单、交付核对表
    └── schools-and-cases.md          # 国内外院校/平台链接、评审标准、案例拆解方法
```

## DSH 运行要点

- Skill 安装在 `~/.dsh/skills/industrial-design-portfolio/`，`references/` 与 `scripts/` 相对本文件目录解析。
- `extract_pptx.py` 仅依赖 Python 标准库，无需安装 `python-pptx`。
- DSH 终端 `python` 不一定在 PATH：先调用 `load_workspace_dependencies`，用返回的 Python 绝对路径执行脚本。
- 生成 PPTX 成稿时，会话若提供 `pptwise` 工具优先使用；否则走 `office-pptx` 的 python-pptx 流程。无论哪种，先完成项目规划与逐页大纲。

## 脚本用法

```powershell
& "<python>" "<skill-dir>\scripts\extract_pptx.py" "<file.pptx>" --json
```

## 核心原则

- 默认先出文字诊断 / 规划 / 清单，不擅自生成文件或图片；
- 团队项目标明个人贡献；网图、AI 图不作为自有产出；
- 数据与结论需可追溯；PDF 网申通常 ≤20MB，前 6 页讲清核心论点。
