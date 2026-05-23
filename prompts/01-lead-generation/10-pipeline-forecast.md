## Pipeline Forecasting & Analysis

**Purpose**: Analyze sales pipeline data and generate forecast with risk assessment.

**Context**: Use before weekly pipeline reviews or monthly forecast calls.

**Prompt**:
```
Analyze the following sales pipeline data and generate a forecast report:

Pipeline data:
{{pipeline_data}}

Historical context:
- Previous quarter close rate: {{close_rate}}
- Average deal cycle: {{avg_cycle}} days
- Average deal size: {{avg_deal_size}}
- Win rate by source: {{win_rate_by_source}}

Analysis requirements:

1. Pipeline Health Score (0-100)
   - Coverage ratio (pipeline vs quota)
   - Weighted pipeline vs target
   - Aged deal risk (deals stalled >30 days)
   - New vs aged pipeline ratio

2. Stage Analysis
   - Conversion rates between each stage
   - Velocity per stage (days)
   - Bottleneck identification
   - Deals at risk per stage

3. Rep-Level Breakdown
   - Individual vs quota performance
   - Win rate variance
   - Activity-to-pipeline conversion
   - Coaching opportunities

4. Forecast by Confidence Level
   - Commit (90%+ confidence)
   - Best case (50-90% confidence)
   - Pipeline (10-50% confidence)
   - Weighted forecast

5. Risk Factors
   - Competitive threats
   - Economic/seasonal factors
   - Rep ramp considerations
   - Deal concentration risk

6. Action Recommendations
   - Top 3 deals to focus on this week
   - Deals to accelerate or disqualify
   - Coaching priorities
   - Gap-filling activities

Output as an executive-ready report with key metrics dashboard at the top.
```

**Variables**:
- `{{pipeline_data}}`: CSV or structured list of pipeline deals
- `{{close_rate}}`: Historical win rate percentage
- `{{avg_cycle}}`: Average sales cycle length in days
