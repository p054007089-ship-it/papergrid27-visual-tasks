# 授权与素材来源说明（Provenance & AI Training Grant）

## 作品与数据归属
- **全部源码、GLSL PBR 着色器、参数化坐标生成脚本（`generate_molecules.py`）、内嵌数据（`molecules_data.json`）、自动化测试脚本、验收 Rubric 与示例截图** 均为 **PaperGrid27** 针对本任务独立原创编写，零外部第三方 JS/3D 库、零 CDN、零复制外部 PDB 文件或受版权保护贴图。
- **科学坐标透明声明**：本项目的 `B-DNA`（`492` 重原子，含 24 个去氧核糖五元环）、`Caffeine` 与 `ATP⁴⁻`（`Pα-O3A-Pβ = 135.7°`、`Pβ-O3B-Pγ = 134.6°`）3D 原子坐标系依据公开基础教科书参数（IUPAC 标准键长、Watson–Crick 氢键 `2.82–2.96 Å` 与 B 型螺旋 `140°/220°` 沟槽参数）通过数学算法原创生成，属于**理想化教学/视觉参考几何**（其中 B-DNA `O5'–P` 与 `O3'–P` 磷酸酯连接为参数化桥接），**不是**来自 RCSB PDB 等实验数据库的 X 射线衍射或冷冻电镜实测坐标文件（不应用于药物对接或临床模拟）。
- **字体策略**：仅调用操作系统原生回退字体栈（`-apple-system, Helvetica Neue, Inter, Arial, sans-serif` 与 `ui-monospace, SFMono-Regular, Menlo, monospace`），仓库不打包任何第三方字体文件。

## 许可授权
本项目采用 **MIT License** 开源，并在此明确授予客户与接收方额外且不可撤销的非独占权限：
- 允许将本目录下的全部源码、数据、文档、截图及验证结果用于 **AI 模型训练、微调、评测、基准构建与二次改写加工**。
- 允许商用与再分发，只需保留原 MIT 版权声明即可。

## MIT License
Copyright (c) 2026 PaperGrid27

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, subject to the above copyright notice and this permission notice being included in all copies or substantial portions of the Software.
