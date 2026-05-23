## Workflow Performance Optimization

**Purpose**: Optimize existing workflows for performance, cost, and reliability.

**Prompt**:
```
Optimize the following existing workflow:

Workflow: {{workflow_name}}
Current performance:
- Average execution time: {{execution_time}}
- Success rate: {{success_rate}}%
- Cost per run: {{cost_per_run}}
- Peak concurrent runs: {{peak_concurrency}}

Bottlenecks identified: {{known_bottlenecks}}

Optimization analysis:

1. Execution Time
   - Bottleneck identification
   - Parallel processing opportunities
   - Caching strategy
   - Query optimization
   - Resource allocation tuning

2. Cost Reduction
   - API call reduction opportunities
   - Compute resource optimization
   - Storage optimization (data retention, compression)
   - Tier optimization (which operations need premium services)

3. Reliability Improvements
   - Error-prone step analysis
   - Idempotency gaps
   - State management improvements
   - Timeout configuration tuning
   - Dependency hardening

4. Scalability
   - Current scaling limits
   - Queue depth management
   - Resource contention analysis
   - Horizontal scaling strategy

5. Monitoring Gaps
   - Missing metrics
   - Alert threshold tuning
   - Logging improvements
   - Tracing instrumentation

For each optimization, provide:
- Expected improvement (quantified)
- Implementation effort (hours)
- Risk level
- Priority ranking
- Implementation steps

Output as prioritized optimization roadmap.
```
