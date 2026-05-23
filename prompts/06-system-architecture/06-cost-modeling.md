## AI System Cost Modeling

**Purpose**: Build comprehensive cost models for AI system operations.

**Prompt**:
```
Build a cost model for the following AI system:

System: {{system_name}}
Components: {{components}}
Usage pattern: {{usage_pattern}} (steady, spiky, growing)
Current monthly cost: {{current_cost}}
Scale: {{scale}} requests/day

Cost categories:

1. Compute Costs
   - Model inference (per-token pricing)
   - Embedding generation
   - Training/fine-tuning
   - Serving infrastructure (GPU/CPU instances)

2. Infrastructure Costs
   - Hosting (servers, serverless)
   - Storage (vector DB, object storage, databases)
   - Networking (data transfer, API gateway)
   - Monitoring and logging

3. API & Third-Party Costs
   - LLM API costs
   - External data sources
   - SaaS integrations
   - Rate limit buffer costs

4. Growth Projections
   - Cost per request at current scale
   - Cost per request at {{growth_1}}x scale
   - Cost per request at {{growth_2}}x scale
   - Breakpoints where unit economics change

5. Optimization Opportunities
   - Model tier optimization (smaller model for simple tasks)
   - Caching strategy savings
   - Batch processing savings
   - Reserved capacity discounts

6. Budget Recommendations
   - Monthly budget forecast (next 12 months)
   - Recommended allocation by category
   - Buffer for unexpected growth
   - Cost alerts and thresholds

Output as an interactive cost model with scenario analysis.
```
