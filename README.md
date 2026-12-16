# 元语 AI（基于 yuan-yu 理论的实现）

> 理论基础：github.com/QiDouZu/yuan-yu（元语=切=唯一原语=读法，五态+元语）。
> 本仓库：基于这个理论的 AI 实现——透明 AI + JEPA 逆向，结构借鉴仿生（不宣称仿生）。

## 核心

- **透明 AI**：参数=权重矩阵，每步=五态账本(σ/R_s/A/θ/φ+K1)，可查可审计。仿生结构(11 机制映射底座算子)，held-out 1.0。
- **JEPA 逆向工程**：观测→底座逆解析（real_parse.py）。
- **中间层**：多维二进制的递推结构（multidim_six_formula.py）。

## 结构

- 底层：切（元语，理论在 yuan-yu）
- 中间：多维二进制递推
- 上层：透明 AI（transparent_ai.py 仿生结构 / transparent_ai_core.py 纯矩阵）+ JEPA 逆向（real_parse.py）

## 原理（为什么仿生结构强）

仿生结构 = 切在生物层的实现。黏菌迷宫法（探索/收缩/阈值）= 切（加轴/减轴/一类二类错误）的最小实现。见 yuan-yu 的「黏菌迷宫法到切推导」。