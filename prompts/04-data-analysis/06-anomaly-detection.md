## Anomaly Detection & Root Cause Analysis

**Purpose**: Identify and diagnose anomalous patterns in business metrics.

**Prompt**:
```
Analyze the following time series data for anomalies:

Metric: {{metric_name}}
Time range: {{time_range}}
Data points: {{data_points}}
Expected pattern: {{expected_pattern}} (stable, trending, seasonal, cyclical)
Alert threshold: {{alert_threshold}} standard deviations

Analysis:

1. Anomaly Identification
   - All detected anomalies with timestamps
   - Deviation magnitude and direction
   - Duration of anomalous period
   - Severity classification (critical, major, minor, warning)

2. Context Analysis
   - Recent changes or events during anomaly period
   - Correlated metric movements
   - External factors (holidays, market events, competitor actions)
   - System/tool changes (deployments, configuration updates)

3. Root Cause Diagnosis
   - Technical causes (errors, latency, downtime)
   - Data causes (tracking issues, pipeline breaks)
   - Business causes (campaign launches, pricing changes)
   - External causes (seasonal, economic, regulatory)

4. Impact Assessment
   - Revenue impact
   - User impact
   - Operational impact
   - Duration of undetected period (detection lag)

5. Response Recommendations
   - Immediate containment actions
   - Short-term fix
   - Long-term prevention
   - Monitoring improvements
   - Communication plan (internal and external)

Output as a structured incident analysis report with timeline.
```
