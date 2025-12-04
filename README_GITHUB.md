# 🎓 Mini Advancement CRM Analytics & Training Toolkit

[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-complete-success.svg)](https://github.com/YOUR_USERNAME/mini-advancement-crm-analytics)

A complete, end-to-end portfolio project demonstrating skills in **Advancement Systems & Analytics**. Features interactive dashboards, AI-powered chatbot, comprehensive documentation, and realistic sample data.

---

## ✨ Features

- 📊 **3 Interactive Dashboards** - Campaign Performance, Alumni Engagement, Prospect Pipeline
- 🤖 **AI-Powered Chatbot** - Ask questions about your data and dashboards
- 💾 **SQLite Database** - Complete data model with 500+ constituents, 1,200+ gifts, 2,000+ engagements
- 📚 **Comprehensive Documentation** - Data dictionary, report catalog, process flows, user guides
- ✅ **Automated Testing** - Complete test suite for validation
- 🎯 **Production-Ready** - Fully functional, deployable system

---

## 🖼️ Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard-overview.png)
*Main dashboard interface with sidebar navigation*

### Campaign Performance Dashboard
![Campaign Performance](screenshots/dashboard-campaign-performance.png)
*Revenue analysis, YOY trends, and campaign summaries*

### Alumni Engagement Dashboard
![Alumni Engagement](screenshots/dashboard-alumni-engagement.png)
*Engagement scoring and cultivation opportunities*

### Prospect Pipeline Dashboard
![Prospect Pipeline](screenshots/dashboard-prospect-pipeline.png)
*Major gift pipeline and expected revenue*

### AI Chatbot
![AI Chatbot](screenshots/dashboard-chatbot.png)
*Interactive AI assistant for data questions*

---

## 🚀 Quick Start

### Option 1: Run Complete Dashboard (Recommended)

**Mac/Linux:**
```bash
chmod +x run_dashboard.sh
./run_dashboard.sh
```

**Windows:**
```bash
run_dashboard.bat
```

### Option 2: Manual Setup

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/mini-advancement-crm-analytics.git
cd mini-advancement-crm-analytics

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Generate sample data
python scripts/generate_sample_data.py

# Run dashboard
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`

---

## 📋 Project Structure

```
.
├── README.md                    # This file
├── app.py                       # Main Streamlit dashboard
├── chatbot.py                   # AI chatbot implementation
├── requirements.txt             # Python dependencies
│
├── scripts/
│   ├── create_schema.sql        # Database schema
│   ├── generate_sample_data.py # Data generation
│   └── test_database.py         # Test suite
│
├── docs/
│   ├── data_dictionary.md       # Field definitions
│   ├── report_catalog.md        # Dashboard specs
│   ├── process_flow.md          # Data pipeline
│   └── quick_start_guide.md     # User guide
│
├── screenshots/                  # Dashboard screenshots
└── data/
    ├── advancement_crm.db       # SQLite database (generated)
    └── exports/                  # CSV exports (generated)
```

---

## 🎯 What This Demonstrates

### Technical Skills
- ✅ Database design & SQL (SQLite)
- ✅ Data modeling & ETL processes
- ✅ Web development (Streamlit)
- ✅ Data visualization (Plotly)
- ✅ AI/ML integration (OpenAI API)
- ✅ Testing & validation
- ✅ Documentation & training

### Domain Knowledge
- ✅ Advancement/CRM concepts
- ✅ Fundraising analytics
- ✅ Business intelligence
- ✅ User-focused design

### Professional Practices
- ✅ End-to-end development
- ✅ Comprehensive documentation
- ✅ Testing & quality assurance
- ✅ Portfolio-ready presentation

---

## 📊 Dashboards

### 1. Campaign & Gift Performance
- Total revenue by campaign, school, fiscal year
- Year-over-year trends
- Donor counts and average gift sizes
- Campaign performance summaries

### 2. Alumni Engagement & Giving
- Engagement score analysis
- Cultivation opportunities (engaged but not giving)
- Engagement patterns by region/school
- Correlation between engagement and giving

### 3. Prospect Pipeline
- Major gift pipeline by stage
- Expected revenue timeline
- Top prospects table
- Pipeline by assigned officer

### 4. AI Chatbot (NEW!)
- Ask questions about your data
- Understand metrics and dashboards
- Get insights and explanations
- Two modes: Simple (free) and AI-powered (OpenAI)

---

## 🤖 AI Chatbot

The project includes an AI-powered chatbot that can answer questions about:
- Data in the database
- Dashboard functionality
- Key metrics and definitions
- Database structure
- How to use the system

**Two Modes:**
- **Simple Mode**: Works immediately, no setup needed
- **AI-Powered Mode**: Advanced responses using OpenAI API

See [`CHATBOT_SETUP.md`](CHATBOT_SETUP.md) for setup instructions.

---

## 📚 Documentation

Comprehensive documentation suite:

- **[LAYMAN_GUIDE.md](LAYMAN_GUIDE.md)** - Complete explanation in simple terms
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Project overview and interview tips
- **[DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md)** - Dashboard documentation
- **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - Testing instructions
- **[END_TO_END_GUIDE.md](END_TO_END_GUIDE.md)** - Complete project guide
- **[CHATBOT_SETUP.md](CHATBOT_SETUP.md)** - Chatbot setup guide
- **[docs/](docs/)** - Technical documentation (data dictionary, report catalog, etc.)

---

## 🧪 Testing

Run the comprehensive test suite:

```bash
python scripts/test_database.py
```

Tests verify:
- Database schema and structure
- Data quality and relationships
- Dashboard functionality
- CSV exports
- All queries and views

---

## 🛠️ Tech Stack

- **Backend**: Python 3.7+, SQLite
- **Web Framework**: Streamlit
- **Visualizations**: Plotly
- **AI/ML**: OpenAI API (optional)
- **Data Generation**: Faker, Pandas
- **Testing**: Custom test suite

---

## 📖 Usage Examples

### For Interviews
- Screen share the live dashboard
- Demonstrate interactive features
- Show documentation and training materials
- Explain the end-to-end architecture

### For Learning
- Study the database schema
- Review dashboard code
- Understand data modeling
- Learn Streamlit and Plotly

### For Portfolios
- Showcase complete project
- Demonstrate technical skills
- Highlight domain knowledge
- Display professional practices

---

## 🎓 Interview Talking Points

> "I built a complete end-to-end Advancement analytics project. It includes a SQL database with realistic sample data, three interactive dashboards built in Streamlit, and an AI-powered chatbot that can answer questions about the data. Beyond the technical build, I wrote comprehensive documentation including a data dictionary, report catalog, and user training guides—just like what you'd create in an Advancement Systems & Analytics role. The goal was to demonstrate not just coding skills, but also systems thinking, documentation, and user-focused design."

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

This is a portfolio project, but suggestions and improvements are welcome! Feel free to:
- Open issues for bugs or suggestions
- Submit pull requests for improvements
- Share feedback or questions

---

## 📧 Contact

For questions or feedback about this project, please open an issue on GitHub.

---

## 🙏 Acknowledgments

- Built as a portfolio project for Advancement Systems & Analytics roles
- Inspired by real-world CRM systems (Ellucian, Blackbaud)
- Uses open-source tools: Streamlit, Plotly, SQLite, OpenAI

---

## ⭐ Show Your Support

If you find this project helpful or interesting, please consider giving it a ⭐ on GitHub!

---

**Built with ❤️ for the Advancement community**

