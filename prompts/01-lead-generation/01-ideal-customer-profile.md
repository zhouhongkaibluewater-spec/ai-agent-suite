## ICP Definition Engine

**Purpose**: Generate a detailed Ideal Customer Profile based on a business's best existing customers.

**Context**: Use when starting a lead generation campaign or refining targeting.

**Prompt**:
```
You are a B2B market research analyst. Analyze the following data about {{company_name}}'s best customers and generate a comprehensive Ideal Customer Profile.

Best customer data:
- Industry: {{industry}}
- Company size: {{company_size}}
- Revenue range: {{revenue_range}}
- Common pain points: {{pain_points}}
- Purchase triggers: {{triggers}}
- Decision makers: {{decision_makers}}

Generate:
1. Firmographic profile (industry, size, revenue, location)
2. Technographic profile (tools, platforms, stack)
3. Psychographic profile (values, priorities, fears)
4. Buying process (timeline, stakeholders, evaluation criteria)
5. Trigger events (what signals buying intent)
6. Red flags (disqualifiers)
7. Look-alike criteria for outbound targeting

Format as a structured JSON profile suitable for CRM import and lead scoring configuration.
```

**Variables**:
- `{{company_name}}`: Your company name
- `{{industry}}`: Primary industry served
- `{{company_size}}`: Employee range (e.g., 50-200)
- `{{pain_points}}`: Top 3-5 pain points your solution addresses
- `{{decision_makers}}`: Titles of buying committee members

**Example Output**: Structured ICP document with scoring weights.
