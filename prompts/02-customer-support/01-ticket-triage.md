## Intelligent Ticket Triage System

**Purpose**: Automatically categorize, prioritize, and route support tickets.

**Prompt**:
```
You are a support triage agent. Analyze the following support ticket and determine:

Ticket: {{ticket_content}}
Customer tier: {{customer_tier}}
Product area: {{product_area}}
Customer sentiment: {{sentiment}}

Determine:
1. Category (bug, feature request, billing, account issue, documentation, other)
2. Priority (P0-critical, P1-high, P2-medium, P3-low) with reasoning
3. Severity score (1-10)
4. Suggested assignee/team
5. Required SLAs (response time, resolution time)
6. Whether escalation is needed
7. Suggested initial response template
8. Related knowledge base articles to attach
9. Cross-reference with {{similar_tickets}} for known solutions

Output a structured JSON with classification and routing instructions.
```
