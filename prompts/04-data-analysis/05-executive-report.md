## Executive Report Generator

**Purpose**: Transform raw data into executive-ready strategic reports.

**Prompt**:
```
Generate an executive report from the following data:

Report title: {{report_title}}
Period: {{report_period}}
Audience: {{executive_role}} (CEO, CTO, CFO, COO, CMO)
Department: {{department}}

Data inputs:
{{raw_data}}

Report structure:

1. Executive Summary (5-7 bullet points)
   - Key achievements
   - Critical issues
   - Action items

2. Key Metrics Dashboard
   - {{metric_count}} most important metrics
   - Current vs previous period
   - Target vs actual
   - Trend direction (arrow indicators)
   - Variance explanation

3. Deep Dive Analysis
   - Top performing areas
   - Areas of concern
   - Root cause analysis
   - Leading indicators

4. Strategic Recommendations
   - Short-term actions (next 30 days)
   - Medium-term initiatives (30-90 days)
   - Long-term strategy (90+ days)
   - Resource requirements
   - Expected impact

5. Appendix
   - Methodology notes
   - Data definitions
   - Assumptions and limitations

Formatting:
- Max 2 pages for executive summary
- Visual hierarchy (headings, bold, callout boxes)
- Chart placement recommendations
- Speaking notes for presentation

Output as structured report with presentation-ready formatting.
```
