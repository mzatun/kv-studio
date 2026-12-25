# 知识可视化专题库 · kv-studio

同一知识点的多种表达形态（科普动画 / 手账双视图讲义 / 线稿 3D 课本 / 原理图解 / 四视图知识图谱 / 分步演算 / 大白话版 / 知识卡片）按**知识点**归档、并列在同一页，形态只作筛选维度。

线上地址：<https://mzatun.github.io/kv-studio/>

## 目录结构

```
kv-studio/
  index.html                     门户（由 build.py 生成）
  manifest.json                  全站唯一数据源
  build.py                       构建脚本：manifest → 门户 + 各专题页
  topics/<slug>/index.html       专题页（生成）
  topics/<slug>/*.html           教程实体文件，文件名前置形态码
```

## 形态码

| 码 | 形态 | 用在哪 |
|---|---|---|
| ANI | 科普动画 | 课前预习、微课片头，先建立直觉 |
| LEC | 手账双视图讲义 | 课上跟读，左实体右公式同步联动 |
| INK | 线稿 3D 课本 | 空间关系看不清时切进三维线框 |
| DIA | 原理图解 | 一屏讲完一条因果链，可打印进讲义 |
| GRAPH | 四视图与知识图谱 | 学期末串体系，看前置与并列 |
| STEP | 分步演算动画 | 算法与操作逐步走一遍 |
| ELI5 | 大白话版 | 零基础补课 |
| CARD | 知识卡片 | 复习抽卡、社媒分发 |

## 现有专题

| 专题 | 目录 | 学科 | 篇数 | 形态 |
|---|---|---|---|---|
| 3D 高斯泼溅 | `topics/3dgs-gaussian/` | 实景三维 | 5 | ANI / LEC / INK / DIA ×2 |
| 空三解算 | `topics/aerial-triangulation/` | 摄影测量 | 4 | LEC / INK / DIA / ANI |
| 最小二乘法 | `topics/least-squares/` | 测量平差 | 6 | ANI / LEC / INK / DIA ×2 / ELI5 |
| 地图投影 | `topics/map-projection/` | 地图学 | 5 | ANI / LEC / INK / DIA ×2 |
| 地理学第一定律 | `topics/tobler-first-law/` | 地理学 | 3 | ANI / LEC / DIA |
| 定量遥感反演 | `topics/quantitative-retrieval/` | 定量遥感 | 4 | ANI / GRAPH / DIA / CARD |
| 拓扑关系与九交模型 | `topics/topology-9im/` | 空间数据库 | 5 | ANI / STEP / DIA ×2 / CARD |
| 无人机飞行控制原理 | `topics/uav-flight-control/` | 无人机 | 3 | INK ×2 / DIA |
| 遥感影像三大特征 | `topics/remote-sensing-three-traits/` | 遥感原理 | 5 | GRAPH / INK / LEC / CARD / DIA |
| 崩岗释光测年 | `topics/benggang-osl-dating/` | 地貌与年代学 | 5 | ANI / DIA / STEP / INK / ELI5 |

合计 10 个知识点、45 篇自包含单文件，8 种形态全部用上，约 31.6 MB（含 4 张信息图配图），单篇最大 6.8 MB。

## 加一个新专题

1. 建目录 `topics/<slug>/`，把该知识点各形态的 html 放进去，文件名前置形态码，例如 `LEC_最小二乘-双视图手账.html`。
2. 在 `manifest.json` 的 `topics` 里加一条：`slug`、`title`、`subject`、`judgement`（一句判断）、`items`（形态码 + 标题 + 文件名 + 这个形态解决什么）。
3. 在仓库根目录跑 `python build.py`，门户与专题页自动重生成，页面上显示的文件体积取自实际字节数。
4. 提交推送。GitHub Pages 静态托管，不需要数据库与后端。

## 入库纪律

- 只收自包含单文件：页面内联 CSS/JS，图片与音频以 data URI 内嵌，不引用外部 CDN。
- 引用同级素材的页面（如某篇需配 1 张信息图 png）把素材一起放进同一专题目录，不通篇外链到别处。
- 同一形态有多版时只留最新一版，旧版靠 git 历史取回。
- 严谨大素材不进库：3DGS 原始序列帧（1019 张 png）、波段光谱旁白音轨（78 个音频）等留在本地生产目录，入库只取已成片的自包含版本。

## 版权

内容用于嘉应学院 GIS／遥感课程教学。文中引用的学术图件保留原出处标注；引用外部论文、数据集与截图时注明来源。商用与再分发请联系作者。

## 姊妹专题

- [个人主页](https://mzatun.github.io/)
- [GIS 基础软件教程](https://mzatun.github.io/jyedu-gis-tutorial/)
- [GEE 遥感智能计算](https://mzatun.github.io/gee-tutorial/)
- [OGE 开放地球引擎](https://mzatun.github.io/oge-tutorial/)
