# Screenshot Guide for GitHub

This guide will help you take professional screenshots of your dashboard for GitHub.

---

## Required Screenshots

Take these 5 screenshots for best presentation:

1. **Dashboard Overview** - Main interface with sidebar
2. **Campaign Performance** - Revenue charts and KPIs
3. **Alumni Engagement** - Engagement analysis
4. **Prospect Pipeline** - Pipeline funnel and prospects
5. **AI Chatbot** - Chatbot interface with example questions

---

## Step-by-Step Instructions

### Step 1: Start the Dashboard

```bash
streamlit run app.py
```

Wait for it to load at `http://localhost:8501`

### Step 2: Take Screenshots

#### Screenshot 1: Dashboard Overview
1. Open the dashboard
2. Make sure sidebar is visible
3. Show the "Campaign Performance" dashboard
4. Capture the full window
5. Save as: `screenshots/dashboard-overview.png`

**What to show:**
- Sidebar with data summary
- Main dashboard area
- At least one chart visible
- Clean, professional look

#### Screenshot 2: Campaign Performance
1. Select "Campaign Performance" dashboard
2. Show filters and KPIs at the top
3. Show at least one chart (revenue by campaign)
4. Show the summary table
5. Save as: `screenshots/dashboard-campaign-performance.png`

**What to show:**
- KPI cards (Total Revenue, Donor Count, etc.)
- Revenue by Campaign chart
- Year-over-Year trend chart
- Campaign summary table

#### Screenshot 3: Alumni Engagement
1. Select "Alumni Engagement" dashboard
2. Show engagement scatter plot
3. Show "Engaged But Not Giving" table
4. Save as: `screenshots/dashboard-alumni-engagement.png`

**What to show:**
- Engagement Score vs Lifetime Giving scatter plot
- Engagement Type Distribution pie chart
- Engaged But Not Giving table (with data visible)

#### Screenshot 4: Prospect Pipeline
1. Select "Prospect Pipeline" dashboard
2. Show pipeline funnel chart
3. Show top prospects table
4. Save as: `screenshots/dashboard-prospect-pipeline.png`

**What to show:**
- Pipeline Metrics KPI cards
- Pipeline by Stage funnel chart
- Expected Revenue by Month chart
- Top Prospects table

#### Screenshot 5: AI Chatbot
1. Check "💬 Ask Questions (AI Chatbot)" in sidebar
2. Ask a question (e.g., "How many donors are in the system?")
3. Show the conversation
4. Save as: `screenshots/dashboard-chatbot.png`

**What to show:**
- Chatbot interface
- At least one question and answer
- Example questions visible
- Clean conversation view

---

## Screenshot Tips

### Best Practices

✅ **DO:**
- Use full-screen browser window
- Hide browser bookmarks/toolbars if possible
- Use high resolution (at least 1920x1080)
- Show actual data (not empty states)
- Keep it clean and professional
- Use consistent browser zoom (100%)

❌ **DON'T:**
- Include personal information
- Show API keys or sensitive data
- Use low resolution
- Include browser UI clutter
- Show error messages
- Use placeholder data

### Tools for Screenshots

**Mac:**
- Built-in: `Cmd + Shift + 4` (select area)
- Built-in: `Cmd + Shift + 3` (full screen)
- Or use: CleanShot X, Snagit

**Windows:**
- Built-in: `Win + Shift + S` (Snipping Tool)
- Or use: Greenshot, ShareX

**Linux:**
- Built-in: `Print Screen` or `Shift + Print Screen`
- Or use: Flameshot, Shutter

### Editing (Optional)

You can enhance screenshots with:
- **Crop** to focus on important areas
- **Add arrows** to highlight features
- **Add text labels** for clarity
- **Adjust brightness/contrast** if needed

Tools: Preview (Mac), Paint (Windows), GIMP, Photoshop

---

## File Naming Convention

Use these exact names:
- `dashboard-overview.png`
- `dashboard-campaign-performance.png`
- `dashboard-alumni-engagement.png`
- `dashboard-prospect-pipeline.png`
- `dashboard-chatbot.png`

**Format:** PNG (best quality) or JPG (smaller file size)

---

## Adding Screenshots to README

After taking screenshots, update `README.md`:

1. Uncomment the screenshot sections
2. Update paths if needed
3. Add descriptive captions

Example:
```markdown
![Campaign Performance Dashboard](screenshots/dashboard-campaign-performance.png)
*Revenue analysis, YOY trends, and campaign summaries*
```

---

## Alternative: Screen Recording

For even better presentation, consider a **short screen recording**:

1. Record a 30-60 second demo
2. Show all 3 dashboards
3. Show chatbot in action
4. Upload to YouTube or GitHub
5. Add link to README

Tools: OBS Studio, QuickTime (Mac), Windows Game Bar

---

## Checklist

Before pushing to GitHub:

- [ ] All 5 screenshots taken
- [ ] Screenshots saved to `screenshots/` folder
- [ ] Files named correctly
- [ ] Screenshots show actual data
- [ ] README updated with screenshot links
- [ ] Screenshots are clear and professional
- [ ] No sensitive information visible

---

## Example Screenshot Layout

For reference, here's what each screenshot should show:

### Dashboard Overview
```
┌─────────────────────────────────────┐
│  Sidebar    │  Main Dashboard      │
│  - Data     │  - Charts            │
│  - Summary  │  - Tables            │
│  - Filters  │  - KPIs              │
└─────────────────────────────────────┘
```

### Campaign Performance
```
┌─────────────────────────────────────┐
│  KPIs: Revenue, Donors, Avg Gift   │
│  ┌──────────┐  ┌──────────┐       │
│  │ Campaign │  │ YOY Trend│       │
│  │ Revenue  │  │ Chart    │       │
│  └──────────┘  └──────────┘       │
│  Campaign Summary Table            │
└─────────────────────────────────────┘
```

---

## Quick Commands

After taking screenshots:

```bash
# Verify screenshots exist
ls -lh screenshots/*.png

# Check file sizes (should be reasonable)
# If too large, compress them

# Add to git
git add screenshots/
git commit -m "Add dashboard screenshots"
```

---

**Your screenshots will make your GitHub repository look professional and impressive!** 📸✨

