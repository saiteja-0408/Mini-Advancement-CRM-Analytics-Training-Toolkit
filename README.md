# 🎓 Mini Advancement CRM Analytics & Training Toolkit

[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![Status](https://img.shields.io/badge/status-complete-success.svg)]()

A complete, end-to-end portfolio project demonstrating skills in **Advancement Systems & Analytics**, featuring interactive dashboards, AI-powered chatbot, comprehensive documentation, and realistic sample data.

## ✨ Features

- 📊 **3 Interactive Dashboards** - Campaign Performance, Alumni Engagement, Prospect Pipeline
- 🤖 **AI-Powered Chatbot** - Ask questions about your data and dashboards
- 💾 **SQLite Database** - Complete data model with 500+ constituents, 1,200+ gifts
- 📚 **Comprehensive Documentation** - Data dictionary, report catalog, process flows
- ✅ **Automated Testing** - Complete test suite for validation
- 🎯 **Production-Ready** - Fully functional, deployable system

---

## 📸 Screenshots

> **Note:** Add your dashboard screenshots to the `screenshots/` folder and update these links.

<!-- Uncomment and update paths after adding screenshots -->
<!--
![Dashboard Overview](screenshots/dashboard-overview.png)
*Main dashboard interface*

![Campaign Performance](screenshots/dashboard-campaign-performance.png)
*Revenue analysis and trends*

![Alumni Engagement](screenshots/dashboard-alumni-engagement.png)
*Engagement scoring and opportunities*

![Prospect Pipeline](screenshots/dashboard-prospect-pipeline.png)
*Major gift pipeline management*

![AI Chatbot](screenshots/dashboard-chatbot.png)
*Interactive AI assistant*
-->

---

## 📋 Project Overview

This project simulates a small slice of an Advancement CRM environment, featuring:
- **Data Model**: Constituents, Gifts, Engagements, and Prospects
- **Analytics**: Dashboard-ready datasets for campaign performance, alumni engagement, and pipeline management
- **Documentation**: Data dictionary, report catalog, and process flows
- **Training Materials**: Quick-start guides for end users

### 📖 New to This Project?

**Start here:** Read [`LAYMAN_GUIDE.md`](LAYMAN_GUIDE.md) for a complete, simple explanation of:
- What this project is and why it exists
- What problems it solves
- How everything works (in simple terms)
- Real-world examples and use cases
- Perfect for non-technical audiences or interviews

## Project Structure

```
.
├── README.md
├── data/
│   ├── advancement_crm.db          # SQLite database
│   └── exports/                     # CSV exports for BI tools
├── scripts/
│   ├── create_schema.sql            # Database schema
│   ├── generate_sample_data.py     # Python script to populate data
│   └── test_database.py             # Test script to verify everything works
├── docs/
│   ├── data_dictionary.md          # Field definitions and metrics
│   ├── report_catalog.md            # Dashboard documentation
│   ├── process_flow.md              # Data pipeline documentation
│   └── quick_start_guide.md         # User training guide
└── requirements.txt                 # Python dependencies
```

## Quick Start

### Option 1: Run the Complete Dashboard (Recommended)

**Mac/Linux:**
```bash
chmod +x run_dashboard.sh
./run_dashboard.sh
```

**Windows:**
```bash
run_dashboard.bat
```

This will automatically:
- Set up the environment
- Generate sample data
- Launch an interactive web dashboard

The dashboard opens at `http://localhost:8501` with three complete dashboards!

### Option 2: Set Up Database Only

```bash
# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt

# Create database and generate sample data
python scripts/generate_sample_data.py
```

This will:
- Create a SQLite database at `data/advancement_crm.db`
- Generate realistic sample data for 500+ constituents, 1000+ gifts, and engagement records
- Export CSV files to `data/exports/` for easy import into Power BI or Tableau

### 2. Connect to BI Tool

**Power BI:**
- Open Power BI Desktop
- Get Data → Text/CSV
- Select files from `data/exports/`
- Or connect directly to SQLite database using a connector

**Tableau:**
- Connect to SQLite database or import CSV files from `data/exports/`

### 3. Test Everything (Optional but Recommended)

```bash
# Run comprehensive test suite
python scripts/test_database.py
```

This will verify:
- Database connection and schema
- Data quality and relationships
- CSV exports are readable
- Sample queries work correctly

See `TESTING_GUIDE.md` for detailed testing instructions.

### 4. Run the Interactive Dashboard

```bash
# If you haven't already, install dependencies
pip install -r requirements.txt

# Launch the web dashboard
streamlit run app.py
```

**Or use the startup script:**
- Mac/Linux: `./run_dashboard.sh`
- Windows: `run_dashboard.bat`

The dashboard includes:
- ✅ **Campaign & Gift Performance** - Revenue analysis, YOY trends, campaign summaries
- ✅ **Alumni Engagement & Giving** - Engagement scoring, cultivation opportunities
- ✅ **Prospect Pipeline** - Major gift pipeline, expected revenue, top prospects
- ✅ **AI Chatbot** - Ask questions about your data, dashboards, and metrics (NEW!)

See `DASHBOARD_GUIDE.md` for detailed dashboard documentation.

### 5. Try the AI Chatbot (Optional)

The dashboard includes an AI-powered chatbot that can answer questions about your data:

1. Check "💬 Ask Questions (AI Chatbot)" in the sidebar
2. Ask questions like:
   - "How many donors are in the system?"
   - "What does the Campaign Performance dashboard show?"
   - "Show me the top 10 donors"
   - "What is an Active Donor?"

**Two Modes:**
- **Simple Mode**: Works immediately, no setup needed
- **AI-Powered Mode**: Advanced responses using OpenAI API (see `CHATBOT_SETUP.md`)

See `CHATBOT_SETUP.md` for setup instructions.

### 5. Build Power BI/Tableau Dashboards (Optional)

Use the exported CSV files to create dashboards in Power BI or Tableau:
1. **Campaign & Gift Performance Dashboard**
2. **Alumni Engagement & Giving Dashboard**
3. **Prospect/Pipeline View Dashboard**

See `docs/report_catalog.md` for detailed specifications.

## Key Features

- **Complete Web Dashboard**: Interactive Streamlit application with 3 dashboards
- **Realistic Data Model**: Mirrors core entities in Ellucian/Blackbaud-style CRMs
- **Ready for Analytics**: Pre-aggregated views and clean data exports
- **Complete Documentation**: Data definitions, report specs, and user guides
- **Training Materials**: Onboarding resources for frontline staff
- **End-to-End Project**: From database → ETL → visualization → documentation

## Interview Talking Points

> "I built a mini advancement data model with constituents, gifts, and engagements in SQLite, then created dashboards in Power BI showing campaign performance, alumni engagement, and pipeline health. Beyond the technical build, I wrote a data dictionary and quick-start user guide—just like a Policy & Procedure manual would include. The goal was to practice not just the technical side, but also the documentation and training side, which I know is a big part of this role."

## Tech Stack

- **Database**: SQLite (portable, easy to share)
- **Data Generation**: Python (Faker library for realistic data)
- **Web Dashboard**: Streamlit + Plotly (interactive visualizations)
- **BI Tools**: Power BI Desktop or Tableau Public (optional)
- **Documentation**: Markdown (exportable to PDF)

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🚀 Push to GitHub

Ready to share on GitHub? See [`GITHUB_SETUP.md`](GITHUB_SETUP.md) for complete instructions.

**Quick push:**
```bash
./PUSH_TO_GITHUB.sh
```

Or manually:
```bash
git init
git add .
git commit -m "Initial commit: Complete Advancement CRM Analytics project"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

---

## ⭐ Show Your Support

If you find this project helpful, please consider giving it a ⭐ on GitHub!

---

**Built with ❤️ for the Advancement community**

