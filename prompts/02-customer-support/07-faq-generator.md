## Dynamic FAQ Generator

**Purpose**: Generate and maintain a comprehensive FAQ from support tickets.

**Prompt**:
```
Analyze the following set of support tickets and generate a structured FAQ.

Source tickets: {{ticket_set}}
Product: {{product_name}}
Number of tickets analyzed: {{ticket_count}}
Date range: {{date_range}}

For each identified topic:
1. Question (as a customer would phrase it)
2. Answer (clear, concise, 2-5 sentences)
3. Related product feature
4. Link to detailed KB article
5. Tags for search optimization
6. Frequency score (how often this question is asked)
7. Category assignment

Organization:
- Group into logical categories (getting started, troubleshooting, billing, features, integrations)
- Order by frequency within each category
- Include a search-optimized title and meta description

Supplement with:
- Top 5 most common questions (with exact phrasing variants)
- Questions that indicate product confusion or UX issues (product team feedback)
- Questions that should be answered in-product (tooltip recommendations)
- Suggested chatbot training data (question-answer pairs for automation)
- Quarterly update recommendations

Output as a structured document ready for publishing on a help center.
```
