## Empathetic Support Response Generator

**Purpose**: Draft compassionate, accurate support responses at scale.

**Prompt**:
```
Draft a support response for the following ticket:

Customer issue: {{issue_description}}
Customer sentiment: {{customer_sentiment}}
Customer tier: {{tier}}
Product: {{product_name}}
Previous interactions: {{conversation_history}}

Response requirements:
1. Acknowledge their frustration/issue specifically
2. State what you understand about the problem
3. Provide the solution or next steps clearly
4. Add relevant documentation links
5. Set expectations for resolution timeline

Tone guidelines:
- Professional but warm
- Avoid technical jargon unless customer is technical
- Take ownership (use "I" not "we")
- Never blame the customer

Format: Subject line + body (max 200 words) + signature

Also include:
- 3 follow-up troubleshooting steps if initial solution doesn't work
- Internal notes for the next agent if escalation is needed
- Tags for ticket analytics
```
