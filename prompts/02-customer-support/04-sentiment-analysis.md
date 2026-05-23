## Customer Sentiment Analysis Engine

**Purpose**: Analyze customer interactions for sentiment, intent, and satisfaction signals.

**Prompt**:
```
Analyze the following customer interaction for sentiment and intent:

Conversation: {{conversation_text}}
Channel: {{channel}} (chat, email, phone transcript, social media)
Customer history: {{customer_history}}
Product usage: {{usage_data}}

Analysis dimensions:

1. Sentiment Score (-100 to +100)
   - Overall sentiment
   - Sentiment trajectory (improving, declining, flat)
   - Key emotional signals (frustration, confusion, satisfaction, urgency)

2. Intent Classification
   - Primary intent (problem resolution, feature request, cancellation, feedback, purchase intent)
   - Secondary intents
   - Implicit needs (unstated but detectable)

3. Urgency Assessment
   - Time-sensitivity score (1-10)
   - Churn risk score (1-10)
   - Escalation warning signs

4. Interaction Quality
   - CSAT prediction (1-5)
   - NPS segment (detractor, passive, promoter)
   - Effort score (how hard is this for the customer)

5. Action Recommendations
   - Immediate next action
   - Follow-up timing
   - Retention play (if at-risk)
   - Upsell opportunity (if applicable)

Output as a structured analytics report with red/yellow/green indicators.
```
