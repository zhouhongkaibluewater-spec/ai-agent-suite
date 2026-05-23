## Lead Scoring Model Designer

**Purpose**: Create a data-driven lead scoring model.

**Context**: Use when setting up or refining lead qualification automation.

**Prompt**:
```
Design a lead scoring model for {{company_name}} in the {{industry}} space.

Business context:
- Average deal size: {{deal_size}}
- Sales cycle length: {{sales_cycle}}
- Target accounts: {{target_accounts}}
- Existing lead sources: {{lead_sources}}
- Conversion rate by source: {{conversion_data}}

Design a 0-100 scoring system with:

1. Demographic/Firmographic Score (0-30 points)
   - Company attributes and weights
   - Role/title hierarchy
   - Geographic relevance

2. Behavioral Score (0-40 points)
   - Website engagement signals
   - Content consumption patterns
   - Email interaction metrics
   - Product demo/usage signals

3. Timing Score (0-30 points)
   - Budget cycle indicators
   - Active buying signals
   - Competitor evaluation triggers
   - Urgency signals

4. Negative scoring rules (disqualifiers)

5. Threshold definitions:
   - Hot (80-100): Route to sales immediately
   - Warm (50-79): Nurture sequence
   - Cold (0-49): Long-term nurture
   - Negative: Remove from sequence

Output a model configuration ready to implement in a CRM or automation tool.
```

**Variables**:
- `{{deal_size}}`: Average deal value (e.g., $10K-$50K)
- `{{sales_cycle}}`: Typical sales cycle duration
- `{{lead_sources}}`: Comma-separated list of lead sources
