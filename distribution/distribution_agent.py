"""
AI Agent Suite — Autonomous Distribution System
Handles content generation, publishing, and promotion.
"""
import os
import json
import requests
import time
import logging
from datetime import datetime
from pathlib import Path

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
log = logging.getLogger(__name__)

class DistributionAgent:
    def __init__(self, config_path=None):
        self.config = self.load_config(config_path)
        self.gumroad_url = "https://gumroad.com/l/ai-agent-suite"
        self.product_name = "AI Agent Automation Suite"
        self.base_dir = Path(__file__).parent.parent

    def load_config(self, path):
        default = {
            "devto_api_key": os.getenv("DEVTO_API_KEY", ""),
            "ai_endpoint": os.getenv("AI_API_ENDPOINT", "https://api.anthropic.com/v1/messages"),
            "ai_key": os.getenv("AI_API_KEY", ""),
            "target_keywords": [
                "ai agent prompts",
                "n8n workflow templates",
                "claude code skills",
                "ai automation tools",
                "build ai agents",
            ],
            "target_subreddits": ["n8n", "ClaudeAI", "automation", "SideProject", "SaaS"],
        }
        if path and Path(path).exists():
            with open(path) as f:
                user_config = json.load(f)
                default.update(user_config)
        return default

    def call_ai(self, prompt, max_tokens=2000):
        """Call AI API for content generation."""
        if not self.config["ai_key"]:
            log.warning("No AI key configured, using template mode")
            return None
        try:
            resp = requests.post(
                self.config["ai_endpoint"],
                headers={
                    "Content-Type": "application/json",
                    "x-api-key": self.config["ai_key"],
                    "anthropic-version": "2023-06-01"
                },
                json={
                    "model": "claude-sonnet-4-20250514",
                    "max_tokens": max_tokens,
                    "messages": [{"role": "user", "content": prompt}]
                },
                timeout=30
            )
            resp.raise_for_status()
            return resp.json()["content"][0]["text"]
        except Exception as e:
            log.error(f"AI call failed: {e}")
            return None

    def generate_seo_article(self, keyword):
        """Generate an SEO-optimized blog post for a target keyword."""
        prompt = f"""Write an SEO-optimized blog post (1500-2000 words) targeting the keyword "{keyword}".

The article should promote the "AI Agent Automation Suite" product naturally (not spammy).
Include practical tips, examples, and value that stands on its own.

Requirements:
- SEO title (include keyword, max 60 chars)
- Meta description (max 160 chars)
- H2 and H3 structure with keyword in headers
- Practical, actionable content
- Natural product mention near end with link: {self.gumroad_url}
- Reading level: 8th grade
- Include a code or prompt example

Add a "Product Recommendation" section at the end (2-3 sentences, non-salesy).
"""
        content = self.call_ai(prompt)
        if not content:
            content = self._fallback_article(keyword)
        return content

    def _fallback_article(self, keyword):
        """Fallback template when AI is unavailable."""
        return f"""# How to {keyword.title()}: A Practical Guide for 2026

*Published on {datetime.now().strftime('%B %d, %Y')}*

## Introduction

If you're reading this, you're probably looking for practical ways to {keyword} without spending weeks on trial and error. This guide covers the essential patterns, tools, and workflows that production AI teams use today.

## Why This Matters Now

In 2026, AI agents have moved from experimental to essential. Companies are deploying autonomous systems for lead generation, customer support, content creation, and data analysis. The gap between "AI could do this" and "AI is doing this" is where value is created.

## Core Patterns

### 1. Start with a Clear Goal
Every successful AI agent implementation starts with a well-defined objective. Instead of "use AI for sales," define "qualify inbound leads and route to the right sales rep within 30 seconds."

### 2. Use Production-Ready Prompts
The difference between a demo and a production system is in the prompt engineering. Include context, constraints, output formats, and edge case handling.

### 3. Automate the Workflow
Tools like n8n let you connect AI models to your existing tools (CRM, email, Slack, databases) without writing custom code. Import a template, configure credentials, and deploy.

### 4. Monitor and Iterate
AI outputs degrade over time as models change. Set up monitoring for output quality, response times, and error rates.

## Getting Started Today

The fastest path is to start with battle-tested templates and adapt them to your use case rather than building from scratch.

---

**Product Recommendation:** The [AI Agent Automation Suite]({self.gumroad_url}) includes 50+ production-ready prompts, 10 n8n workflow templates, and 8 Claude Code skills — everything you need to build and deploy AI agents that automate real business workflows.
"""
        return content

    def publish_devto(self, article_data):
        """Publish article to Dev.to."""
        if not self.config["devto_api_key"]:
            log.warning("No Dev.to API key configured, skipping publish")
            return False
        try:
            resp = requests.post(
                "https://dev.to/api/articles",
                headers={
                    "api-key": self.config["devto_api_key"],
                    "Content-Type": "application/json"
                },
                json={
                    "article": {
                        "title": article_data["title"],
                        "description": article_data.get("description", ""),
                        "body_markdown": article_data["body"],
                        "tags": article_data.get("tags", ["ai", "automation", "productivity"]),
                        "published": article_data.get("published", False),
                        "main_image": article_data.get("image", ""),
                        "canonical_url": article_data.get("canonical_url", ""),
                        "series": article_data.get("series", "")
                    }
                },
                timeout=30
            )
            resp.raise_for_status()
            result = resp.json()
            log.info(f"Published to Dev.to: {result.get('url', 'unknown')}")
            return result.get('url', '')
        except Exception as e:
            log.error(f"Dev.to publish failed: {e}")
            return False

    def save_article(self, content, filename):
        """Save generated article to file."""
        output_dir = self.base_dir / "distribution" / "articles"
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / filename
        with open(path, 'w') as f:
            f.write(content)
        log.info(f"Article saved: {path}")
        return path

    def run_content_pipeline(self):
        """Generate and publish content for all target keywords."""
        log.info("=== Starting Content Pipeline ===")
        results = []

        for keyword in self.config["target_keywords"]:
            log.info(f"Generating article for: {keyword}")
            content = self.generate_seo_article(keyword)
            if not content:
                continue

            # Extract title from first line
            lines = content.strip().split('\n')
            title = lines[0].replace('# ', '').strip()

            # Save locally
            slug = keyword.lower().replace(' ', '-')[:50]
            filename = f"{slug}-{datetime.now().strftime('%Y%m%d')}.md"
            self.save_article(content, filename)

            # Prepare article data
            article_data = {
                "title": title,
                "description": content.split('\n')[2:4] or [f"Practical guide to {keyword}"],
                "body": content,
                "tags": ["ai", "automation", keyword.split()[0]],
                "published": False,  # Draft by default
            }

            # Publish to Dev.to
            url = self.publish_devto(article_data)
            results.append({"keyword": keyword, "title": title, "url": url})

            # Rate limit
            time.sleep(5)

        log.info(f"Content pipeline complete. {len(results)} articles generated.")
        return results

    def generate_social_posts(self):
        """Generate social media promotion posts."""
        prompt = f"""Generate 5 social media posts to promote the "AI Agent Automation Suite" product (${self.gumroad_url}$).

Mix of formats:
1. Twitter/X thread (5 tweets)
2. LinkedIn post (professional, value-focused)
3. Reddit post for r/n8n (helpful, not salesy)
4. Indie Hackers post (builder perspective)
5. Hacker News Show HN

Each should be self-contained and provide value even without clicking the link."""
        content = self.call_ai(prompt)
        if not content:
            log.warning("Could not generate social posts")
            return None

        path = self.base_dir / "distribution" / "social_posts.md"
        with open(path, 'w') as f:
            f.write(content)
        log.info(f"Social posts saved: {path}")
        return path

    def run(self):
        """Main entry point."""
        log.info("=" * 60)
        log.info("AI Agent Suite — Distribution Agent")
        log.info(f"Started: {datetime.now().isoformat()}")
        log.info("=" * 60)

        # Step 1: Generate SEO content
        articles = self.run_content_pipeline()

        # Step 2: Generate social posts
        self.generate_social_posts()

        # Step 3: Summary
        print("\n" + "=" * 60)
        print("DISTRIBUTION SUMMARY")
        print("=" * 60)
        if articles:
            for a in articles:
                status = "✅ Published" if a["url"] else "📄 Saved locally"
                print(f"  {status}: {a['title']}")
        else:
            print("  📄 Articles saved locally (no distribution credentials configured)")
        print(f"\nTo publish these articles:")
        print(f"  1. Set DEVTO_API_KEY environment variable")
        print(f"  2. Set AI_API_KEY for AI-powered content generation")
        print(f"  3. Run: python distribution_agent.py")
        print(f"\nManual publish also available:")
        print(f"  - Check distribution/articles/ for generated content")
        print(f"  - Post to Dev.to, Medium, or your blog")
        print(f"  - Share on Reddit: r/n8n, r/ClaudeAI, r/automation")
        print(f"  - Post on Hacker News (Show HN)")
        print("=" * 60)


if __name__ == "__main__":
    agent = DistributionAgent()
    agent.run()
