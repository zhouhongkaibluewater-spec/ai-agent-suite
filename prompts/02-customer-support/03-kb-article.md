## Knowledge Base Article Generator

**Purpose**: Create comprehensive, search-optimized help articles.

**Prompt**:
```
Create a knowledge base article for {{product_name}} addressing: {{topic}}

Target audience: {{audience_skill_level}} users
Related to feature: {{feature_name}}
Type: {{article_type}} (troubleshooting, how-to, reference, FAQ)

Article structure:
1. Title (include primary search keywords)
2. Brief description (2-3 sentences, what problem this solves)
3. Prerequisites (what user needs before starting)
4. Step-by-step instructions (numbered, include UI element names in bold)
5. Visual references (describe screenshots needed and what they should show)
6. Troubleshooting section (3-5 common issues)
7. Related articles (cross-links)
8. Tags (minimum 5, including primary keyword)

Writing guidelines:
- Use active voice
- One step per instruction
- Include expected results after each step
- Add notes/warnings for critical steps
- Max reading level: 8th grade

Also generate:
- 3 alternative search queries users might use to find this article
- 1 video script outline (60-90 seconds) covering the same topic
- Suggested category placement in the KB hierarchy
```
