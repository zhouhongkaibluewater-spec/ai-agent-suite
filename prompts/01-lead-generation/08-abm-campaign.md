## ABM Campaign Architect

**Purpose**: Design a multi-touch account-based marketing campaign.

**Context**: Use when launching a 1:1 or 1:few ABM campaign targeting high-value accounts.

**Prompt**:
```
Design a 90-day ABM campaign targeting {{account_count}} accounts in the {{industry}} sector.

Campaign parameters:
- Target accounts: {{target_accounts}}
- Average deal size: {{deal_size}}
- Campaign goal: {{campaign_goal}}
- Channels available: {{channels}}
- Budget: {{budget}}
- Team size: {{team_size}}

Design:

Phase 1: Account Intelligence (Days 1-10)
- Research framework per account
- Key stakeholder mapping
- Trigger event monitoring
- Account scoring and prioritization

Phase 2: Multi-Channel Engagement (Days 11-45)
- Channel strategy per account tier
- Content mapping per buying stage
- Ad retargeting strategy
- Direct mail / event strategy
- Sales outreach coordination

Phase 3: Acceleration & Close (Days 46-90)
- Demo/pilot acceleration plays
- Objection handling by account
- Stakeholder expansion tactics
- Competitive displacement plays

Metrics & Measurement:
- Leading indicators (engagement score, pipeline influence)
- Lagging indicators (meetings, pipeline, revenue)
- Attribution model
- Reporting cadence

For each phase, include specific tactics, templates, and success criteria.
```

**Variables**:
- `{{account_count}}`: Number of target accounts
- `{{channels}}`: Available channels (email, LinkedIn, events, etc.)
- `{{budget}}`: Campaign budget
