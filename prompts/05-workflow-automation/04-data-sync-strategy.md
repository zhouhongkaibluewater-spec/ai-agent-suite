## Data Synchronization Strategy

**Purpose**: Design reliable data synchronization between systems.

**Prompt**:
```
Design a data synchronization strategy between {{source_system}} and {{target_system}}.

Sync requirements:
- Direction: {{sync_direction}} (uni-directional, bi-directional)
- Frequency: {{sync_frequency}} (real-time, hourly, daily, batch)
- Data volume: {{data_volume}} records per sync
- Latency requirement: {{latency_requirement}}
- Conflict resolution: {{conflict_resolution}} (source wins, target wins, latest wins, manual)

Data mapping:
{{data_mapping}}

Design:

1. Sync Architecture
   - Change data capture (CDC) approach
   - Incremental vs full refresh
   - Delta detection strategy (timestamps, checksums, event logs)
   - State tracking (watermark, cursor, version vectors)

2. Conflict Resolution
   - Conflict detection logic
   - Resolution rules per field
   - Merging strategy
   - Conflict logging and alerting

3. Error Recovery
   - Partial sync recovery
   - Data consistency validation
   - Reconciliation process
   - Resync capability

4. Performance Considerations
   - Batch size optimization
   - Parallel processing strategy
   - Throttling and rate limiting
   - Peak load handling

5. Monitoring
   - Sync success/failure rate
   - Lag time tracking
   - Data quality metrics
   - Drift detection

6. Security
   - Data encryption (in transit and at rest)
   - Credential management
   - Audit trail
   - PII handling

Output as a detailed sync specification with error scenarios covered.
```
