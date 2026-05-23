## Analytics Dashboard Designer

**Purpose**: Design data dashboards that align with business goals and drive action.

**Prompt**:
```
Design a {{dashboard_type}} dashboard for {{stakeholder_role}} at {{company_name}}.

Business context:
- Primary goal: {{business_goal}}
- Key metric: {{north_star_metric}}
- Data sources available: {{data_sources}}
- Update frequency: {{update_frequency}}
- Access level: {{access_level}}

Dashboard sections:

1. Executive Summary (top row)
   - {{metric_count}} key metrics with sparklines
   - Period-over-period comparisons
   - Status indicators (green/yellow/red)
   - Target vs actual progress

2. Trend Analysis
   - Time series visualization ({{time_range}})
   - Anomaly detection highlights
   - Forecast projection ({{forecast_period}})
   - Seasonality adjustments

3. Segmentation
   - Breakdown by {{dimension_1}}, {{dimension_2}}, {{dimension_3}}
   - Cohort analysis
   - Behavior patterns
   - High-value segment identification

4. Action Items
   - Alerts and thresholds
   - Recommended actions
   - Owner assignment
   - Follow-up tracking

Technical specifications:
- Tool/platform: {{dashboard_tool}}
- Data refresh architecture
- User permission model
- Export/sharing capabilities

Include:
- Wireframe description for each section
- Chart type recommendations (with rationale)
- Color scheme and accessibility notes
- Filter/drill-down design
- Mobile layout adaptation
- Implementation timeline
```
