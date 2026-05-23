## A/B Test Results Analyzer

**Purpose**: Analyze A/B test data and provide statistically sound recommendations.

**Prompt**:
```
Analyze the following A/B test results:

Test name: {{test_name}}
Test duration: {{test_duration}} days
Sample size (control): {{control_size}}
Sample size (variant): {{variant_size}}
Metric: {{primary_metric}}
Control result: {{control_result}}
Variant result: {{variant_result}}
Statistical significance: {{statistical_significance}}%
Confidence level: {{confidence_level}}%

Analysis:

1. Validity Check
   - Sample size adequacy (power analysis)
   - Duration adequacy (full business cycles?)
   - Novelty effect assessment
   - Segmentation interaction effects
   - Day-of-week / seasonality effects
   - Multiple comparison correction (if applicable)

2. Primary Metric Analysis
   - Observed lift/difference
   - Confidence interval
   - Practical significance (vs statistical)
   - Effect size (Cohen's d or relative)
   - Bayesian probability of being better

3. Secondary Metrics
   - Impact on other key metrics
   - Unexpected effects
   - Guardrail metric violations
   - Segment-level analysis

4. Business Impact
   - Revenue impact (if applicable)
   - Implementation cost/effort
   - Risk assessment
   - Scaling considerations

5. Decision & Recommendations
   - Launch, iterate, or kill
   - If launch: rollout strategy (percentage, geo)
   - If iterate: what to change
   - Follow-up test design

Output as a structured analysis report with visual data summaries.
```
