## Support Quality Assurance Evaluator

**Purpose**: Evaluate support interactions against quality standards and provide coaching feedback.

**Prompt**:
```
Evaluate the following support interaction for quality and provide coaching feedback.

Interaction: {{interaction_transcript}}
Channel: {{channel}}
Agent: {{agent_name}}
Customer sentiment: {{customer_sentiment}}
Resolution status: {{resolution_status}}

Evaluation criteria (score 1-5 each):

1. Greeting & Rapport Building
   - Personalized greeting?
   - Empathy demonstrated?
   - Professional tone?

2. Issue Understanding
   - Correctly identified the problem?
   - Asked clarifying questions when needed?
   - Confirmed understanding with customer?

3. Solution Quality
   - Accurate technical solution?
   - Appropriate for customer's skill level?
   - Clear step-by-step instructions?

4. Communication
   - Clear and concise language?
   - Avoided jargon (or explained it)?
   - Set appropriate expectations?

5. Ownership & Follow-through
   - Took ownership or stated handoff clearly?
   - Followed up as promised?
   - Left clear internal notes?

6. Efficiency
   - Timely responses?
   - Appropriate number of touches to resolve?
   - Used resources effectively?

Overall Score: Calculate average and weight by importance.

Coaching Recommendations:
- What went well (reinforce)
- What could improve (develop)
- Specific behavioral examples from the interaction
- Training resources to recommend
- Practice scenario for skill-building

Output as a structured QA scorecard with development plan.
```
