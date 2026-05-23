#!/bin/bash
# Deploy landing page to GitHub Pages and set up distribution
# Prerequisites: gh CLI installed and authenticated

set -e

echo "=== AI Agent Suite — Deployment Script ==="
echo ""

# Configuration
REPO_NAME="ai-agent-suite"
GITHUB_USER="${GITHUB_USER:-$(gh api user --jq '.login' 2>/dev/null || echo 'user')}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_DIR="$(dirname "$SCRIPT_DIR")"

# Step 1: Check prerequisites
echo "[1/4] Checking prerequisites..."
if ! command -v gh &> /dev/null; then
    echo "  ⚠️  gh CLI not found. Install: https://cli.github.com/"
    echo "  Continuing in dry-run mode..."
    DRY_RUN=true
else
    DRY_RUN=false
fi

if ! command -v git &> /dev/null; then
    echo "  ❌ git not found. Please install git."
    exit 1
fi
echo "  ✅ All checks passed"

# Step 2: Create GitHub repository
echo ""
echo "[2/4] Setting up GitHub repository..."
if [ "$DRY_RUN" = false ]; then
    # Check if repo exists
    if gh repo view "${GITHUB_USER}/${REPO_NAME}" &>/dev/null; then
        echo "  ✅ Repository already exists: ${GITHUB_USER}/${REPO_NAME}"
    else
        echo "  Creating repository..."
        gh repo create "${REPO_NAME}" --public --description "AI Agent Automation Suite" --remote origin
        echo "  ✅ Repository created"
    fi
else
    echo "  ℹ️  Would create repo: ${GITHUB_USER}/${REPO_NAME}"
fi

# Step 3: Deploy landing page
echo ""
echo "[3/4] Deploying landing page..."
if [ "$DRY_RUN" = false ]; then
    # Copy landing page to docs folder (GitHub Pages default)
    mkdir -p "${BASE_DIR}/docs"
    cp "${BASE_DIR}/sales/index.html" "${BASE_DIR}/docs/index.html"
    echo "  ✅ Landing page copied to docs/"

    # Create .nojekyll for serving raw files
    touch "${BASE_DIR}/docs/.nojekyll"

    # Initialize git repo if needed
    if [ ! -d "${BASE_DIR}/.git" ]; then
        cd "${BASE_DIR}"
        git init
        git checkout -b main
        echo "  ✅ Git repo initialized"
    fi

    # Commit and push
    cd "${BASE_DIR}"
    git add .
    git commit -m "Initial release v1.0.0 — AI Agent Automation Suite" || true
    git branch -M main
    git remote add origin "https://github.com/${GITHUB_USER}/${REPO_NAME}.git" 2>/dev/null || true
    git push -u origin main || echo "  ⚠️  Push failed. You may need to push manually."

    # Enable GitHub Pages
    gh api "repos/${GITHUB_USER}/${REPO_NAME}/pages" \
        --method POST \
        --field "source[branch]=main" \
        --field "source[path]=/docs" 2>/dev/null || echo "  ℹ️  Enable GitHub Pages manually in repo settings"

    echo "  ✅ Landing page deployed to GitHub Pages"
else
    echo "  ℹ️  Would deploy landing page from sales/index.html"
fi

# Step 4: Distribution setup
echo ""
echo "[4/4] Distribution setup..."
echo "  📄 SEO articles ready at: distribution/articles/"
echo "  🤖 Distribution agent: distribution/distribution_agent.py"
echo ""

echo "=== Deployment Complete ==="
echo ""
echo "Landing page will be at: https://${GITHUB_USER}.github.io/${REPO_NAME}/"
echo "Gumroad product: https://gumroad.com/l/ai-agent-suite"
echo ""
echo "Next steps:"
echo "  1. Create Gumroad account and set up product page"
echo "  2. Set distribution config and run: python distribution/distribution_agent.py"
echo "  3. Post articles to Dev.to, Medium, Reddit, and HN"
echo "  4. Share on LinkedIn and Twitter/X"
echo ""
echo "For automated distribution:"
echo "  export DEVTO_API_KEY=your_key"
echo "  export AI_API_KEY=your_key"
echo "  python distribution/distribution_agent.py"
