# Deployment Instructions

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `ai-agent-suite`
3. Description: "AI Agent Automation Suite — Production-ready prompts, n8n workflows, and Claude Code skills"
4. Visibility: Public
5. Don't initialize with README (we have one)

## Step 2: Push to GitHub

```bash
cd /mnt/c/Users/zhoull11/ai-agent-suite

# Configure git if not done
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Add and commit
git add .
git commit -m "Initial release v1.0.0 — AI Agent Automation Suite"

# Add remote and push
git remote add origin https://github.com/YOUR_USERNAME/ai-agent-suite.git
git push -u origin main
```

## Step 3: Enable GitHub Pages

1. Go to repo Settings → Pages
2. Source: Deploy from branch
3. Branch: main, folder: /docs
4. Save

Landing page will be at: `https://YOUR_USERNAME.github.io/ai-agent-suite/`

## Step 4: Create Gumroad Product

1. Sign up at https://gumroad.com
2. Create new product
3. Use the copy from `sales/gumroad-listing.md`
4. Upload the package from `dist/ai-agent-suite-v1.0.0.tar.gz`
5. Set price: $29 (launch special)
6. Enable customer emails
7. Publish

## Step 5: Set Up Distribution

```bash
# Install dependencies
pip install requests

# Set credentials (optional — articles work without AI)
export DEVTO_API_KEY=your_devto_api_key
export AI_API_KEY=your_anthropic_api_key

# Run distribution agent
python distribution/distribution_agent.py
```

## Step 6: Manual Distribution

Post to these channels:

1. **Dev.to** — Publish articles from `distribution/articles/`
2. **Reddit** — Post to r/n8n, r/ClaudeAI, r/automation, r/SideProject
3. **Hacker News** — Show HN post
4. **LinkedIn** — Share the landing page
5. **Twitter/X** — Thread about the release
6. **Indie Hackers** — Post about your launch
7. **Product Hunt** — Consider a launch

## Updating

When you update the product:
1. Update files
2. Re-run: `scripts/package.sh`
3. Commit and push to GitHub
4. Update Gumroad file
5. Write changelog and announce
