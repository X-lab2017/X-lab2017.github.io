# 开放模型派生网络

引用地址 · <https://www.x-lab.info/lineage/>

以 5,777 个模型版本为样本，沿着模型卡声明的 5,111 条派生关系观察技术复用。

[Qwen3.8-27B](https://www.x-lab.info/lineage/#base1) [Qwen3.8-Flash-Next](https://www.x-lab.info/lineage/#base2) [MiniMax-H3](https://www.x-lab.info/lineage/#base3) [Qwen3.5-9B](https://www.x-lab.info/lineage/#base5)

HUGGING FACE · 2026.10.16

## 一个点，一个模型版本

连线从基座通向声明使用它的派生版本。选择下方六个基座之一，高亮它的所有下游版本。

模型版本

5,777

直接派生关系

5,111

相互分离的模型群

727

基座模型 · 01

## Qwen3.8-27B

样本中有 227 个版本直接声明沿用这个基座。继续向下追踪，还能找到 219 个未计入直接派生的版本。

直接派生

227

更远的下游

219

下游合计（去重）

446

[查阅模型卡](https://huggingface.co/Qwen/Qwen3.8-27B)

基座模型 · 02

## Qwen3.8-Flash-Next

样本中有 123 个版本直接声明沿用这个基座。继续向下追踪，还能找到 75 个未计入直接派生的版本。

直接派生

123

更远的下游

75

下游合计（去重）

198

[查阅模型卡](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

基座模型 · 03

## MiniMax-H3

样本中有 118 个版本直接声明沿用这个基座。继续向下追踪，还能找到 28 个未计入直接派生的版本。

直接派生

118

更远的下游

28

下游合计（去重）

146

[查阅模型卡](https://huggingface.co/MiniMaxAI/MiniMax-H3)

基座模型 · 04

## Qwen3.5-4B

样本中有 94 个版本直接声明沿用这个基座。继续向下追踪，还能找到 30 个未计入直接派生的版本。

直接派生

94

更远的下游

30

下游合计（去重）

124

[查阅模型卡](https://huggingface.co/Qwen/Qwen3.5-4B)

基座模型 · 05

## Qwen3.5-9B

样本中有 81 个版本直接声明沿用这个基座。继续向下追踪，还能找到 67 个未计入直接派生的版本。

直接派生

81

更远的下游

67

下游合计（去重）

148

[查阅模型卡](https://huggingface.co/Qwen/Qwen3.5-9B)

基座模型 · 06

## Qwen-Image-2.1

样本中有 66 个版本直接声明沿用这个基座。继续向下追踪，还能找到 22 个未计入直接派生的版本。

直接派生

66

更远的下游

22

下游合计（去重）

88

[查阅模型卡](https://huggingface.co/Qwen/Qwen-Image-2.1)

图 01 颜色区分相连的模型群，部分颜色重复使用。点越大，样本中直接派生版本越多。图中距离只为排布服务。

## 怎样读这张图

## 先读一次沿用

先看一条可以独立查证的路径。千问数学版沿用千问通用版，英伟达团队又以数学版为基础继续开发。对于第一代通用模型，第二代是直接派生，第三代是通过数学版传递的复用。

Qwen2.5-7B → [Qwen2.5-Math-7B ↗](https://huggingface.co/Qwen/Qwen2.5-Math-7B/blob/b101308fe89651ea5ce025f25317fea6fc07e96e/README.md) → [OpenMath-Nemotron-7B ↗](https://huggingface.co/nvidia/OpenMath-Nemotron-7B/blob/ae96272a10a973161ce1e9940d10b920ced87da1/README.md)

<https://www.x-lab.info/lineage/#scope>

## 再读研究边界

本图依据《2026 中国开源发展报告》评审稿第五章图 5-8 的数据重绘，取自 2026 年 10 月 16 日的 Hugging Face 快照。上游按数据集次序连续取 12,000 条模型记录，保留两端均在样本内、由模型卡明确声明的基座关系。样本没有随机抽取，不能据此推算全平台的分布。
我们按直接派生数选出六个基座，沿有向边逐层追踪并按版本去重。下游合计不含起点。这里只计可追踪的派生，不能推断模型能力或实际部署量。

[原报告第 90 页](https://github.com/X-lab2017/2026-COSD-Report/blob/main/report/v1.0/reading/05.md#p-90) [节点与关系表](https://github.com/X-lab2017/2026-COSD-Report/tree/3dde766fa1e74dec1fff56aef6a995b7e5f14b5a/data/editions/v1.0/chapters/05) [复现本图](https://github.com/X-lab2017/X-lab2017.github.io/blob/main/portal/lineage.py)

## 从派生数到 ModelRank

ModelRank 论文另用 2024 年 7 月至 2026 年 2 月的 20 个月面板，研究影响力如何沿派生关系传递。论文中的累计分析图含 721,364 个模型。上图使用单日样本，图中各项计数都不是 ModelRank 得分。
[论文与复现材料](https://www.x-lab.info/publications/#modelrank)
