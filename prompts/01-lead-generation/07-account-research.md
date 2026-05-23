## Account Research & Enrichment

**Purpose**: Deep-dive research on target accounts for ABM campaigns.

**Context**: Use before prioritizing accounts for outbound or for account-based marketing.

**Prompt**:
```
Research the following target account for an ABM campaign:

Company: {{company_name}}
Industry: {{industry}}
Target department: {{target_department}}
Trigger event: {{trigger_event}}

Research depth:

1. Company Overview
   - Founded, funding history, valuation
   - Leadership team (CEO, CTO, CRO/VP Sales)
   - Recent hiring patterns (what roles are they scaling?)
   - Office locations

2. Business Health
   - Revenue trends (if available)
   - Employee growth/decline
   - Recent news or press coverage
   - Product launches or pivots

3. Technology Stack
   - CRM, marketing automation, sales tools
   - Analytics and data infrastructure
   - Communication and collaboration tools
   - Gaps in their stack

4. Pain Points & Opportunities
   - Role-specific challenges for {{target_role}}
   - Competitive pressure indicators
   - Regulatory/compliance needs
   - Scaling challenges

5. Org Chart & Decision Map
   - Economic buyer
   - Technical evaluator
   - Champion candidates
   - Potential blockers

6. Engagement Strategy
   - Channel recommendations per stakeholder
   - Messaging themes per role
   - Mutual connection opportunities
   - Event/conference overlap

Output as a structured account dossier.
```

**Variables**:
- `{{trigger_event}}`: IPO, funding round, leadership change, etc.
- `{{target_role}}`: Primary buyer role
