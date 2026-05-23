# AI Agent Automation Suite — Setup Guide

## Quick Start

### 1. Prompts (Works with Any LLM)
1. Browse `prompts/` by category
2. Copy a prompt
3. Replace variables in `{{double brackets}}`
4. Paste into Claude, ChatGPT, or any LLM

### 2. n8n Workflows
1. Open n8n (v1.0+)
2. Workflows → Import from File
3. Select a `.json` file from `workflows/`
4. Configure credentials:
   - AI API endpoint and key
   - CRM/email/Slack credentials
   - Database connections
5. Set environment variables (or use n8n credentials)
6. Test and activate

### 3. Claude Code Skills
```bash
mkdir -p ~/.claude/skills
cp skills/*.yaml ~/.claude/skills/
# Restart Claude Code
```

## Environment Variables

Set these in your n8n environment or `.env` file:

```env
# AI Provider
AI_API_ENDPOINT=https://api.anthropic.com/v1/messages
AI_API_KEY=sk-ant-...

# Lead Enrichment
CRM_API_KEY=...
SLACK_WEBHOOK_URL=...

# Support Triage
LINEAR_API_KEY=...
LINEAR_TEAM_ID=...

# Social Monitoring
SUBREDDITS=n8n,ClaudeAI,automation
SEARCH_KEYWORDS=ai+agent+automation
BRAND_NAME=your-company

# Invoice Processing
INVOICE_SHEET_ID=...
APPROVAL_URL=...

# Meeting Notes
NOTION_TASK_DB_ID=...

# Data Sync
SOURCE_SYNC_QUERY=SELECT * FROM ...
SOURCE_API_URL=...
TARGET_BASE_ID=...
SYNC_LOG_SHEET_ID=...

# Competitor Intel
JINA_API_KEY=...
COMPETITORS=competitor1,competitor2
```

## Workflow Dependencies

| Workflow | Required Services |
|----------|------------------|
| Lead Enrichment | AI API, HubSpot/Salesforce, Slack |
| Content Repurposing | AI API |
| Support Triage | Gmail, AI API, Slack, Linear |
| Social Monitoring | AI API, Slack |
| Invoice Processing | Gmail, AI API, Google Sheets, Slack |
| Meeting Notes | AI API, Notion, Slack |
| Competitor Intel | AI API, Jina AI, Slack |
| Email Auto-Responder | Gmail, AI API, Slack |
| Data Sync Bridge | Source DB, AI API, Target DB/API |
| Multi-Agent Campaign | AI API, Slack |

## File Structure

```
ai-agent-suite/
├── prompts/               # 50+ AI prompts by category
│   ├── 01-lead-generation/      (10 prompts)
│   ├── 02-customer-support/     (8 prompts)
│   ├── 03-content-automation/   (10 prompts)
│   ├── 04-data-analysis/        (8 prompts)
│   ├── 05-workflow-automation/  (8 prompts)
│   └── 06-system-architecture/  (6 prompts)
├── workflows/             # 10 n8n workflow JSON files
├── skills/                # 8 Claude Code YAML skills
├── docs/
│   ├── SETUP.md           # This guide
│   └── PROMPT_GUIDE.md    # Prompt usage guide
├── sales/
│   └── index.html         # Landing page
└── distribution/
    ├── distribution_agent.py   # Automated distribution
    └── articles/               # SEO blog posts
```

## License

- Personal use: One purchase, one developer
- Commercial use: Included, use in client projects
- Redistribution: Not permitted (each team member needs their own copy)

## Updates

This suite is updated quarterly with:
- New prompts for latest AI models
- Additional n8n workflow templates
- Improved Claude Code skills
- Bug fixes and optimizations

Updates are free for all existing customers.
