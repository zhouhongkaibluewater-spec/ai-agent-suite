## Meeting Discovery Script Generator

**Purpose**: Generate qualification questions and discovery scripts for sales calls.

**Context**: Use before prospect meetings to prepare targeted discovery.

**Prompt**:
```
Generate a discovery call script for a meeting with {{prospect_role}} at {{company}} ({{industry}}, {{company_size}} employees).

Known information:
- Current situation: {{current_situation}}
- Expressed needs: {{expressed_needs}}
- Decision timeline: {{timeline}}
- Budget indication: {{budget_range}}
- Other stakeholders: {{stakeholders}}

Generate:

1. Opening (2 min)
   - Context-setting statement
   - Agenda for the call
   - Value of their time

2. Discovery Questions by Category (15 min)
   - Situation questions (current state, what's working)
   - Problem questions (pain points, impact)
   - Implication questions (cost of inaction)
   - Need-payoff questions (value of solution)
   - Budget questions (without asking directly)
   - Authority questions (decision process)
   - Timeline questions (urgency drivers)

3. Qualification Criteria
   - Must-have signals (BANT/CHAMP/MEDDIC)
   - Warning signs
   - Next-step triggers

4. Custom Demo Focus
   - What features to prioritize based on needs
   - What use cases to lead with
   - What competitors to differentiate against

5. Closing (3 min)
   - Summary of discovered needs
   - Proposed next steps
   - Stakeholder alignment plan

Format each section with exact phrasing suggestions.
```

**Variables**:
- `{{current_situation}}`: What you know about their current setup
- `{{expressed_needs}}`: What they've told you they need
- `{{stakeholders}}: Other decision makers involved`
