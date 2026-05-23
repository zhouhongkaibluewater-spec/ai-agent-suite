## Multi-Channel Outreach Sequence Builder

**Purpose**: Design personalized multi-channel outreach sequences that convert.

**Context**: Use when planning a new campaign for a specific ICP segment.

**Prompt**:
```
Design a {{channel_count}}-channel outreach sequence for {{product_name}} targeting {{target_role}} at {{target_industry}} companies.

The sequence should:
1. Span {{duration}} days
2. Include {{channel_count}} touchpoints across email, LinkedIn, and {{additional_channel}}
3. Personalize based on {{personalization_signals}}
4. Include A/B test variants for the first 3 touchpoints
5. Define escalation triggers (positive/negative signals)
6. Include objection handling templates for the top 3 objections

Value proposition: {{value_prop}}
Key differentiator: {{differentiator}}
Competitive alternative: {{competitor}}

For each touchpoint, specify:
- Channel
- Day
- Subject line / hook
- Body template (with personalization variables)
- CTA
- Success metric
- Follow-up trigger

Include a sequence scoring rubric to track effectiveness.
```

**Variables**:
- `{{target_role}}`: Job title of the buyer
- `{{duration}}`: Number of days (typically 14-30)
- `{{personalization_signals}}`: Data points used for personalization
- `{{value_prop}}`: Core value proposition in one sentence
