## Content Repurposing Engine

**Purpose**: Transform one content format into multiple distribution-optimized variants.

**Prompt**:
```
Repurpose the following source content into {{target_count}} distribution formats.

Source content:
{{source_content}}
Source format: {{source_format}} (blog, video, podcast, webinar, report)

Target formats (generate all):
1. Twitter thread (15-20 tweets, numbered, with thread hook)
2. LinkedIn carousel (8-10 slides, each with headline + 2-3 bullet points)
3. LinkedIn text post (1200-1500 characters, personal anecdote opening)
4. Instagram caption (200-300 words, with emojis and line breaks)
5. Email newsletter blurb (3 versions: 50, 100, 150 words)
6. Reddit post (r/{{subreddit}}, value-first, no hard selling)
7. Podcast show notes (5 key takeaways + quotes)
8. YouTube video script (3-5 min, hook → content → CTA structure)

Brand guidelines: {{brand_guidelines}}
Target audience per platform: {{audience_per_platform}}
Content calendar slots: {{calendar_slots}}

For each format, include:
- Platform-specific optimization (character limits, formatting, best posting time)
- Visual recommendations (images, charts, screenshots needed)
- Engagement hooks (questions, polls, discussion starters)
- UTM tracking parameters
- Cross-promotion notes (tag accounts, link to other formats)
```
