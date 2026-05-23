## Workflow Monitoring & Observability Setup

**Purpose**: Set up comprehensive monitoring for automated workflows.

**Prompt**:
```
Design a monitoring and observability system for:

System being monitored: {{system_name}}
Components: {{components}}
Workflow types: {{workflow_types}}
Scale: {{scale}} executions per day
Criticality: {{criticality}}

Monitoring design:

1. Metrics Collection
   - Key metrics per component (latency, error rate, throughput)
   - Business metrics (conversion, engagement, revenue)
   - Custom metric definitions
   - Collection method (push vs pull, agents, SDKs)

2. Logging Strategy
   - Log levels and categories
   - Structured logging format (JSON schema)
   - Centralized log aggregation
   - Log retention policy
   - PII redaction rules

3. Distributed Tracing
   - Trace propagation (trace ID, span context)
   - Service map visualization
   - Bottleneck identification
   - Error correlation

4. Alerting Rules
   - Metric-based alerts (thresholds, anomalies)
   - Log-based alerts (error patterns)
   - Composite alerts (multiple signals)
   - Notification routing

5. Dashboard Design
   - Executive dashboard (business metrics)
   - Operations dashboard (system health)
   - Developer dashboard (debugging)
   - SLO/SLI tracking

6. Incident Response
   - Alert → ticket workflow
   - Runbooks per alert type
   - Escalation procedures
   - Post-mortem automation

Output monitoring architecture with implementation priorities.
```
