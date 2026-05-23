## AI System Scaling Strategy

**Purpose**: Design scaling strategy for AI systems from prototype to production.

**Prompt**:
```
Design a scaling strategy for an AI system transitioning from {{current_stage}} to {{target_stage}}.

Current state:
- Users: {{current_users}}
- Daily requests: {{current_requests}}
- Response time (P95): {{current_latency}}
- Monthly cost: {{current_cost}}
- Team size: {{current_team}}

Target state:
- Users: {{target_users}} ({{growth_multiplier}}x growth)
- Daily requests: {{target_requests}}
- Response time target: {{target_latency}}
- Cost budget: {{target_budget}}

Scaling dimensions:

1. Infrastructure Scaling
   - Vertical vs horizontal scaling analysis
   - Auto-scaling configuration
   - Geographic distribution (multi-region)
   - Load balancing strategy
   - Database scaling (read replicas, sharding)

2. Application Architecture
   - Monolith → microservices decomposition
   - Caching layers (CDN, application cache, model cache)
   - Async processing (queues, event-driven)
   - Service mesh considerations

3. AI-Specific Scaling
   - Model serving infrastructure
   - Batch inference strategy
   - Model distillation for latency
   - Caching frequent queries
   - Speculative decoding

4. Cost Optimization
   - Compute cost per request targets
   - Reserved capacity vs on-demand
   - Spot/preemptible instance usage
   - Tiered service levels

5. Team & Process
   - Team structure scaling
   - Deployment frequency
   - Testing strategy expansion
   - Runbook automation

For each phase, specify:
- Architecture changes
- Cost implications
- Risk factors
- Rollback plan
- Success metrics

Output as phased scaling plan with milestones.
```
