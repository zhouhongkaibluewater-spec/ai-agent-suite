## Error Handling & Recovery Framework

**Purpose**: Design robust error handling and recovery strategies for automated workflows.

**Prompt**:
```
Design an error handling framework for the following automated workflow:

Workflow: {{workflow_name}}
Criticality: {{criticality}} (low, medium, high, mission-critical)
Run frequency: {{frequency}}
Dependencies: {{dependencies}}
Data sensitivity: {{data_sensitivity}}

Error handling components:

1. Error Classification
   - Transient errors (timeouts, rate limits, network)
   - Permanent errors (auth failures, invalid data, missing resources)
   - Business errors (validation failures, constraint violations)
   - System errors (infrastructure, dependencies down)

2. Retry Strategy
   - Retry count and intervals (exponential backoff formula)
   - Max retry duration
   - Circuit breaker pattern
   - Dead letter queue design

3. Fallback Procedures
   - Graceful degradation options
   - Manual intervention triggers
   - Alternative processing paths
   - Data reconciliation process

4. Notification & Escalation
   - Alert severity levels
   - Notification channels (email, Slack, PagerDuty)
   - Escalation matrix (who, when, how)
   - Communication templates per error type

5. Recovery Procedures
   - Auto-recovery steps
   - Manual recovery runbook
   - Data consistency verification
   - Partial success handling
   - Rollback strategy

6. Monitoring & Alerting
   - Error rate thresholds
   - SLI/SLO definitions
   - Dashboard metrics
   - Post-mortem template

Output as a comprehensive error handling specification.
```
