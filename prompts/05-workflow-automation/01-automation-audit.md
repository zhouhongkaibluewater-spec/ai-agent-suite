## Business Process Automation Audit

**Purpose**: Identify and analyze automation opportunities in business operations.

**Prompt**:
```
Analyze the following business process for automation opportunities:

Department: {{department}}
Process: {{process_name}}
Current owner: {{process_owner}}
Frequency: {{frequency}} (hourly, daily, weekly, monthly)
Volume: {{volume}} transactions per period
Current tools used: {{current_tools}}

Audit dimensions:

1. Process Mapping
   - Step-by-step flow
   - Decision points
   - Handoffs between people/systems
   - Error-prone steps
   - Bottlenecks identified

2. Automation Potential Score (1-10 each)
   - Rule-based vs judgment-based
   - Structured vs unstructured data
   - Integration availability
   - Exception rate
   - Stability of process

3. Impact Analysis
   - Time saved per automation
   - Cost reduction potential
   - Error reduction potential
   - Employee satisfaction impact
   - Customer experience impact

4. Technical Feasibility
   - Required integrations
   - Data access requirements
   - API availability
   - Security/compliance constraints
   - Implementation complexity

5. Automation Recommendation
   - Recommended approach (full automation, human-in-loop, assisted)
   - Tool stack (n8n, Make, Zapier, custom)
   - Implementation phases
   - Quick wins (can be done in <1 week)
   - ROI calculation

6. Risk Assessment
   - Failure modes
   - Fallback procedures
   - Monitoring requirements
   - Change management needs

Output as a structured automation opportunity assessment.
```
