#!/bin/bash
# Script to push project to GitHub

echo "🚀 GitHub Push Script for Mini Advancement CRM Analytics"
echo "=========================================================="
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing Git repository..."
    git init
    echo "✅ Git initialized"
    echo ""
fi

# Check if remote exists
if ! git remote | grep -q origin; then
    echo "⚠️  No remote repository configured."
    echo ""
    echo "Please run these commands:"
    echo "  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git"
    echo ""
    echo "Or set it up now:"
    read -p "Enter your GitHub username: " username
    read -p "Enter your repository name: " repo_name
    
    if [ ! -z "$username" ] && [ ! -z "$repo_name" ]; then
        git remote add origin "https://github.com/$username/$repo_name.git"
        echo "✅ Remote added: https://github.com/$username/$repo_name.git"
    else
        echo "❌ Skipping remote setup. Please add it manually."
        exit 1
    fi
    echo ""
fi

# Check for uncommitted changes
if [ -z "$(git status --porcelain)" ]; then
    echo "✅ No changes to commit"
else
    echo "📝 Staging all changes..."
    git add .
    echo "✅ Files staged"
    echo ""
    
    echo "💾 Committing changes..."
    git commit -m "Update: Complete Advancement CRM Analytics project with AI chatbot and documentation"
    echo "✅ Changes committed"
    echo ""
fi

# Check current branch
current_branch=$(git branch --show-current 2>/dev/null || echo "main")
if [ -z "$current_branch" ]; then
    git checkout -b main
    current_branch="main"
fi

echo "📤 Pushing to GitHub..."
echo "Branch: $current_branch"
echo ""

# Push to GitHub
if git push -u origin $current_branch; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo ""
    echo "Next steps:"
    echo "1. Add screenshots to screenshots/ folder"
    echo "2. Update README.md with screenshot links"
    echo "3. Add repository topics/tags on GitHub"
    echo "4. Create a release (optional)"
    echo ""
    echo "See GITHUB_SETUP.md for detailed instructions"
else
    echo ""
    echo "❌ Push failed. Common issues:"
    echo "  - Authentication required (use Personal Access Token)"
    echo "  - Remote URL incorrect"
    echo "  - No internet connection"
    echo ""
    echo "Troubleshooting:"
    echo "  - Check remote: git remote -v"
    echo "  - Verify authentication"
    echo "  - See GITHUB_SETUP.md for help"
fi

