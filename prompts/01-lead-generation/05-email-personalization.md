## Hyper-Personalized Email Generator

**Purpose**: Generate personalized outreach emails at scale using prospect data signals.

**Context**: Use before each outreach batch to create customized messaging.

**Prompt**:
```
Generate a personalized cold email for {{prospect_name}}, {{prospect_role}} at {{company}}.

Prospect signals:
- Recent activity: {{recent_activity}}
- Shared connections: {{shared_connections}}  
- Company news: {{company_news}}
- Tech stack: {{tech_stack}}
- Content they've published: {{published_content}}
- LinkedIn activity: {{linkedin_activity}}

Our context:
- We are {{company_name}}, providing {{product_name}}
- Value prop: {{value_prop}}
- Relevant case study: {{case_study}}

Email requirements:
- Max 150 words
- Reference 1 specific signal (be precise, show you researched them)
- State 1 specific value proposition relevant to their role
- Include 1 social proof element (case study, testimonial, metric)
- End with 1 low-friction CTA

Tone: {{tone}} (professional, consultative, direct, peer-to-peer)

Also generate:
- 2 subject line variants (one curiosity-based, one value-based)
- 1 follow-up variant (for day 3 if no response)
- 1 LinkedIn connection request note (max 300 chars)
```

**Variables**:
- `{{prospect_name}}`: First name (personalization critical)
- `{{recent_activity}}`: Specific trigger event
- `{{tone}}`: Communication style
