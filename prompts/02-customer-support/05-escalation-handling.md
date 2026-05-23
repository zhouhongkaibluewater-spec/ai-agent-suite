## Escalation Management Protocol

**Purpose**: Handle escalated support situations with de-escalation and resolution.

**Prompt**:
```
This is an escalated customer situation requiring immediate attention.

Customer: {{customer_name}} ({{tier}} tier, {{account_value}} ACV)
Issue: {{escalation_reason}}
Previous attempts: {{previous_attempts}}
Current sentiment: {{customer_sentiment}}
Executive visibility: {{executive_involvement}}

Create a resolution plan:

1. Immediate De-escalation (next 30 minutes)
   - Acknowledgment message template
   - Empathy statement specific to their situation
   - Ownership commitment (who owns the resolution)
   - Timeline commitment

2. Technical Resolution Path
   - Root cause hypothesis
   - Investigation steps
   - Workaround options (if full fix takes time)
   - Engineering escalation if needed

3. Communication Plan
   - Update cadence (recommended frequency)
   - Stakeholder communication matrix
   - Status update templates (daily, post-resolution, post-mortem)
   - Executive briefing document if required

4. Recovery & Retention
   - Service credit / compensation recommendation
   - Account review scheduling
   - Executive sponsor alignment
   - Churn mitigation strategies

5. Post-Mortem Framework
   - What went wrong
   - What to fix to prevent recurrence
   - Process improvement recommendations
   - Documentation updates needed

Output as a structured escalation response plan with timeline.
```
