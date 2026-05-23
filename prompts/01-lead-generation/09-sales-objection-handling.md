## Objection Handling Playbook Generator

**Purpose**: Generate a comprehensive objection handling playbook for sales teams.

**Context**: Use when training sales teams or preparing for competitive deals.

**Prompt**:
```
Create a sales objection handling playbook for {{product_name}} in the {{industry}} market.

Common objections to address:
1. "We already use {{competitor}}"
2. "It's too expensive / not in budget"
3. "We're not ready / timing isn't right"
4. "We need to see more case studies"
5. "We built our own solution internally"
6. "We need to check with {{stakeholder}}"
7. "Your product is missing {{feature}}"
8. "We're happy with our current provider"

Product context:
- Price point: {{price}}
- Key differentiators: {{differentiators}}
- Typical ROI timeline: {{roi_timeline}}
- Main competitor: {{main_competitor}}
- Top customer industries: {{customer_industries}}

For each objection, provide:
1. The objection (exact phrasing)
2. The hidden concern (what they really mean)
3. The empathy statement
4. The reframe (shift perspective)
5. The evidence (data point, case study, or demo)
6. The check (confirm you've addressed their concern)
7. The next step (move the deal forward)

Include a "Most Dangerous Objection" prioritization section ranking which objections kill deals most often.
```

**Variables**:
- `{{competitor}}`: Main competitor being compared against
- `{{feature}}`: Common missing feature request
- `{{differentiators}}`: Unique selling points
