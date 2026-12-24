# 度量

度量（Measures）用来定义业务指标的计算口径。把「总产量」「完工率」「不良率」等指标写成语义模型里的度量后，AI 回答问题时会直接按统一公式生成 SQL，避免每次计算口径不一致。

## 为什么要定义度量 { #why }

定义度量的目的是**方便大模型理解指标的语义**：这个指标叫什么、统计口径是什么、用哪几个字段算出来的。

Archer 会把每个度量的名称、聚合公式和业务描述一起提供给大模型，作为这个模型的指标清单。大模型据此判断用户问的是哪个指标、该按什么口径统计，再把选中的度量编译成 SQL：

- **有度量时**，大模型按度量里写死的口径计算，同一个问题每次结果一致，也能正确理解「完工率」这类需要业务定义的指标。
- **没有度量时**，大模型只能从物理字段名反推口径，把「需求量」和「需求量合计」当成两个不同的东西，同一个问题可能每次给出不一样的 SQL。

因此业务描述写得越具体，大模型越能选对指标。建议在描述里写清统计范围和单位，例如「所有物料需求用量的合计（不含已取消工单）」。

## 配置度量指标 { #measures }

1. 在「语义模型」标签页打开一个模型，向下滚动到「度量指标 (Measures)」区块。
2. 点击「添加业务度量」新增一条指标，或在已有指标上修改。
3. 填写指标名称、聚合公式和业务描述，然后点击编辑器右上角「保存生效」。

![度量指标编辑](../../assets/data-access/semantic-modeling/measure-entity-association-editor.png)

**字段说明**：

- **指标名称**（必填）：指标的唯一标识，建议使用清晰的英文或业务缩写（如 `total_production_qty`、`completion_rate`）。
- **聚合公式**（必填）：先用聚合函数读取字段，再做算术运算。常见写法：
  - 基础聚合：`count(*)`、`sum(qty)`、`avg(completion_qty)`
  - 复合计算：`sum(completion_qty) / sum(qty)`（完工率）
  - 进阶聚合：`weighted_avg(price, weight=quantity)`、`trimmed_mean(revenue, low=0, high=1000000)`
- **业务描述**：用中文说明指标含义和业务口径（例如「完工数量合计与生产数量合计的比值」），帮助 AI 在提问时准确匹配到该指标。

## 公式校验与除零保护 { #validation }

编辑公式时，系统会自动编译并校验字段绑定：

- 输入框右侧显示绿色对勾，表示编译通过且引用的字段有效。
- 如果公式引用了不存在的字段或语法有误，输入框下方会提示具体错误原因。
- 包含除法的公式（如 `sum(completion_qty) / sum(qty)`）会自动启用除零保护（在生成的 SQL 中使用 `NULLIF`），防止分母为 0 时查询报错。

## 自定义聚合 { #aggregations }

当多个指标需要复用同一套带条件的聚合逻辑时，可以在「自定义聚合 (Custom Aggregations)」区块定义可复用模板：

1. 点击「添加自定义聚合」，填写模板名称和聚合公式模板。
2. 在公式中用 `{value}` 接收调用处传入的字段，用 `{参数名}` 声明额外参数。例如：
   - `COUNT(CASE WHEN {value} = 2 THEN 1 END)`
   - `AVG(CASE WHEN {value} BETWEEN {low} AND {high} THEN {value} END)`
3. 点击「添加参数」声明模板中的参数，并可选填默认 SQL（留空则调用时必须按名传参）。
4. 在上方的度量指标公式中按模板名称调用即可。

**调用示例**：

- 假设定义了名为 `trimmed_mean` 的自定义聚合，公式为 `AVG(CASE WHEN {value} BETWEEN {low} AND {high} THEN {value} END)`，并声明了参数 `low`（默认 SQL 可填 `0`）和 `high`（默认 SQL 留空）。
- 在「度量指标 (Measures)」中按模板名调用并按名传参：
  - `trimmed_mean(revenue, low=0, high=1000000)`（显式传入 `low` 和 `high`）
  - `trimmed_mean(revenue, high=500000)`（`low` 使用默认 SQL `0`，按名覆盖 `high`）
- 若模板只使用了 `{value}`（例如模板 `completed_count` 的公式为 `COUNT(CASE WHEN {value} = 2 THEN 1 END)`），直接传入列名即可：`completed_count(status)`。

## 验证度量结果 { #verify }

保存模型后，点击编辑器顶部的「查询预览」：

1. 在左侧勾选一个或多个刚配置好的度量指标（也可以在下方输入临时别名和公式测试新口径）。
2. 选择一个[列](dimensions.md)作为分组条件，点击「预览 SQL」检查生成的聚合 SQL，或点击「运行查询」核对真实返回数值。

详细操作见[查询预览](index.md#preview)。
