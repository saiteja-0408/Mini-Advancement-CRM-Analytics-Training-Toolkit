#!/bin/bash
# Complete GitHub Setup Script
# This script will guide you through creating and pushing to GitHub

echo "🚀 Complete GitHub Setup for Mini Advancement CRM Analytics"
echo "============================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo -e "${YELLOW}Initializing Git repository...${NC}"
    git init
    echo -e "${GREEN}✅ Git initialized${NC}"
    echo ""
fi

# Check if already committed
if [ -z "$(git log --oneline 2>/dev/null)" ]; then
    echo -e "${YELLOW}Staging all files...${NC}"
    git add .
    echo -e "${GREEN}✅ Files staged${NC}"
    echo ""
    
    echo -e "${YELLOW}Creating initial commit...${NC}"
    git commit -m "Initial commit: Complete Advancement CRM Analytics project

- Interactive Streamlit dashboards (3 dashboards)
- AI-powered chatbot for data questions  
- SQLite database with realistic sample data
- Comprehensive documentation suite
- Automated testing and validation
- Production-ready system"
    echo -e "${GREEN}✅ Initial commit created${NC}"
    echo ""
else
    echo -e "${GREEN}✅ Repository already has commits${NC}"
    echo ""
fi

# Check current branch
current_branch=$(git branch --show-current 2>/dev/null || echo "main")
if [ -z "$current_branch" ]; then
    git checkout -b main
    current_branch="main"
fi

echo -e "${YELLOW}Current branch: ${current_branch}${NC}"
echo ""

# Check if remote exists
if git remote | grep -q origin; then
    remote_url=$(git remote get-url origin)
    echo -e "${GREEN}✅ Remote already configured:${NC}"
    echo "   $remote_url"
    echo ""
    read -p "Do you want to use this remote? (y/n): " use_existing
    if [ "$use_existing" != "y" ]; then
        git remote remove origin
        remote_exists=false
    else
        remote_exists=true
    fi
else
    remote_exists=false
fi

if [ "$remote_exists" = false ]; then
    echo ""
    echo -e "${YELLOW}📝 GitHub Repository Setup${NC}"
    echo "================================"
    echo ""
    echo "You need to create a GitHub repository first:"
    echo ""
    echo "1. Go to: https://github.com/new"
    echo "2. Repository name: (e.g., mini-advancement-crm-analytics)"
    echo "3. Description: Complete end-to-end Advancement CRM Analytics project"
    echo "4. Choose Public or Private"
    echo "5. DO NOT initialize with README, .gitignore, or license"
    echo "6. Click 'Create repository'"
    echo ""
    read -p "Press Enter after you've created the repository..."
    echo ""
    
    read -p "Enter your GitHub username: " username
    read -p "Enter your repository name: " repo_name
    
    if [ -z "$username" ] || [ -z "$repo_name" ]; then
        echo -e "${RED}❌ Username and repository name are required${NC}"
        exit 1
    fi
    
    remote_url="https://github.com/$username/$repo_name.git"
    git remote add origin "$remote_url"
    echo -e "${GREEN}✅ Remote added: $remote_url${NC}"
    echo ""
fi

# Final confirmation
echo ""
echo -e "${YELLOW}Ready to push to GitHub!${NC}"
echo "================================"
echo "Repository: $(git remote get-url origin 2>/dev/null || echo 'Not set')"
echo "Branch: $current_branch"
echo ""
read -p "Push to GitHub now? (y/n): " push_now

if [ "$push_now" = "y" ]; then
    echo ""
    echo -e "${YELLOW}📤 Pushing to GitHub...${NC}"
    
    if git push -u origin $current_branch; then
        echo ""
        echo -e "${GREEN}✅ Successfully pushed to GitHub!${NC}"
        echo ""
        repo_url=$(git remote get-url origin | sed 's/\.git$//' | sed 's/git@github.com:/https:\/\/github.com\//')
        echo -e "${GREEN}🎉 Your repository is now live at:${NC}"
        echo "   $repo_url"
        echo ""
        echo "Next steps:"
        echo "1. ✅ Add screenshots (see SCREENSHOT_GUIDE.md)"
        echo "2. ✅ Add repository topics/tags on GitHub"
        echo "3. ✅ Update repository description"
        echo "4. ✅ Create a release (optional)"
        echo ""
        echo "See GITHUB_SETUP.md for detailed next steps"
    else
        echo ""
        echo -e "${RED}❌ Push failed${NC}"
        echo ""
        echo "Common issues:"
        echo "1. Authentication required"
        echo "   - Use Personal Access Token instead of password"
        echo "   - Generate at: https://github.com/settings/tokens"
        echo ""
        echo "2. Repository doesn't exist"
        echo "   - Make sure you created it on GitHub first"
        echo "   - Check the repository name is correct"
        echo ""
        echo "3. Permission denied"
        echo "   - Verify your GitHub username"
        echo "   - Check repository permissions"
        echo ""
        echo "Try again after fixing the issue, or push manually:"
        echo "  git push -u origin $current_branch"
    fi
else
    echo ""
    echo "Repository is ready to push. Run this command when ready:"
    echo "  git push -u origin $current_branch"
    echo ""
    echo "Or run this script again and choose 'y' when prompted."
fi

echo ""
echo -e "${GREEN}Setup complete!${NC}"

