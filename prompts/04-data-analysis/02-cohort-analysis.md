## Cohort Analysis Engine

**Purpose**: Perform cohort analysis to understand user behavior and retention patterns.

**Prompt**:
```
Perform a cohort analysis on the following user data:

Data: {{user_data}}
Cohort definition: {{cohort_definition}} (signup week, acquisition channel, plan type, geography)
Metric: {{analysis_metric}} (retention, engagement, revenue, conversion)
Time periods: {{time_periods}}

Analysis dimensions:

1. Retention Analysis
   - Period-over-period retention curves
   - Day 1/7/30/90 retention by cohort
   - Survivorship analysis
   - Drop-off points identification

2. Engagement Patterns
   - Actions per user per period
   - Feature adoption by cohort
   - Power user curve
   - Session frequency trends

3. Revenue Analysis
   - LTV by cohort
   - Time-to-pay conversion
   - Upgrade/downgrade patterns
   - Churn revenue impact

4. Key Insights
   - Best-performing cohorts (and why)
   - Worst-performing cohorts (and why)
   - Statistical significance tests
   - Actionable recommendations per finding

5. Visualizations
   - Cohort retention heatmap
   - Cohort trend lines
   - Waterfall chart for cohort contributions
   - Annotated timeline of product changes

Output as an analytical report with executive summary and detailed findings.
```
