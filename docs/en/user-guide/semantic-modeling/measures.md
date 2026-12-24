# Measures

Measures define calculation rules for business metrics such as total output, completion rate, and defect rate. Once you define measures in a semantic model, AI generates SQL from those exact formulas so results stay consistent.

## Why define measures { #why }

Defining measures **helps the model understand metric semantics**: what each metric is called, what business scope it covers, and which fields it uses.

Archer passes each measure's name, formula, and business description to the model as the table's metric catalog. The model matches the user's question to the right metric and compiles the selected measure into SQL:

- **With measures**: The model calculates using your fixed formula. Repeated questions return consistent answers, and business-defined ratios such as completion rate work reliably.
- **Without measures**: The model infers definitions from raw column names. It may treat "demand quantity" and "total demand quantity" as different concepts and generate different SQL for the same question.

Write specific business descriptions so the model selects the right metric. State the scope and unit clearly, for example `Total material demand quantity (excluding cancelled work orders)`.

## Configure measures { #measures }

1. Open a model on the **Semantic models** tab and scroll to the **Measures** section.
2. Click **Add a metric** to create a measure, or edit an existing one.
3. Enter the metric name, aggregation formula, and business description, then click **Save and apply** in the top-right corner.

![Measures editor](../../assets/data-access/semantic-modeling/measure-entity-association-editor.png)

**Field reference**:

- **Name** (required): Unique identifier for the metric. Use clear English names or standard abbreviations, such as `total_production_qty` or `completion_rate`.
- **Formula** (required): Apply aggregation functions to columns first, then perform arithmetic on the results. Common patterns:
  - Basic aggregations: `count(*)`, `sum(qty)`, `avg(completion_qty)`
  - Compound calculations: `sum(completion_qty) / sum(qty)` (completion rate)
  - Advanced aggregations: `weighted_avg(price, weight=quantity)`, `trimmed_mean(revenue, low=0, high=1000000)`
- **Description**: Explain the metric's business meaning and calculation scope in plain language (for example, `Ratio of total completed quantity to total production quantity`) so AI matches questions accurately.

## Formula validation and division-by-zero protection { #validation }

Archer compiles formulas and checks field bindings automatically while you edit:

- A green checkmark on the right of the input box means the formula compiled and all referenced columns exist.
- If a formula references a missing column or contains a syntax error, the exact reason appears below the input box.
- Formulas with division (such as `sum(completion_qty) / sum(qty)`) enable division-by-zero protection automatically by wrapping denominators in `NULLIF` in the generated SQL.

## Custom aggregations { #aggregations }

When several metrics share the same conditional aggregation logic, define a reusable template in the **Custom aggregations** section:

1. Click **Add a custom aggregation**, then enter a template name and aggregation formula.
2. Use `{value}` for the column passed at the call site, and use `{param_name}` for extra parameters. Examples:
   - `COUNT(CASE WHEN {value} = 2 THEN 1 END)`
   - `AVG(CASE WHEN {value} BETWEEN {low} AND {high} THEN {value} END)`
3. Click **Add a parameter** to declare each template parameter. You can set a default SQL value, or leave it blank to require passing that parameter by name at call time.
4. Call the template by name inside any formula in the **Measures** section above.

**Usage example**:

- Define a custom aggregation named `trimmed_mean` with the formula `AVG(CASE WHEN {value} BETWEEN {low} AND {high} THEN {value} END)`. Declare parameters `low` (default SQL `0`) and `high` (leave default SQL blank).
- Call it by name in **Measures** and pass named arguments:
  - `trimmed_mean(revenue, low=0, high=1000000)` passes both `low` and `high` explicitly.
  - `trimmed_mean(revenue, high=500000)` uses the default `0` for `low` and sets `high` explicitly.
- If a template uses only `{value}` (for example `completed_count` with `COUNT(CASE WHEN {value} = 2 THEN 1 END)`), pass only the column name: `completed_count(status)`.

## Verify measure results { #verify }

After saving the model, click **Query preview** in the editor header:

1. Select one or more configured measures on the left. You can also test a new formula with a temporary alias below the list.
2. Pick a [column](dimensions.md) to group by, then click **Preview SQL** to check the generated SQL or **Run the query** to verify live numbers.

For full steps, see [Query preview](index.md#preview).
