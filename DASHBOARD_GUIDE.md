# Dashboard Guide: Running the Web Application

This project includes a **complete, interactive web dashboard** built with Streamlit that you can run locally.

---

## Quick Start

### Option 1: Using the Startup Script (Easiest)

**Mac/Linux:**
```bash
chmod +x run_dashboard.sh
./run_dashboard.sh
```

**Windows:**
```bash
run_dashboard.bat
```

The script will:
1. Create a virtual environment (if needed)
2. Install all dependencies
3. Generate sample data (if database doesn't exist)
4. Launch the dashboard in your browser

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate data (if not already done)
python scripts/generate_sample_data.py

# 4. Run the dashboard
streamlit run app.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

---

## Dashboard Features

### 🎯 Three Complete Dashboards

#### 1. Campaign & Gift Performance
- **KPI Cards**: Total revenue, donor count, gift count, average gift size
- **Visualizations**:
  - Revenue by Campaign (bar chart)
  - Revenue by School (bar chart)
  - Year-over-Year Trend (line chart)
- **Filters**: Fiscal year, campaign, school, date range
- **Table**: Campaign performance summary

#### 2. Alumni Engagement & Giving
- **KPI Cards**: Engaged alumni count, average engagement score, high engagement/low giving opportunities
- **Visualizations**:
  - Engagement Score vs Lifetime Giving (scatter plot)
  - Engagement Type Distribution (pie chart)
- **Filters**: Region, minimum engagement score, time period
- **Table**: Engaged but not giving list (exportable to CSV)

#### 3. Prospect Pipeline
- **KPI Cards**: Total pipeline value, weighted pipeline, prospect count, in solicitation
- **Visualizations**:
  - Pipeline by Stage (funnel chart)
  - Expected Revenue by Month (bar chart)
- **Filters**: Stage, assigned officer, minimum probability
- **Tables**: Top prospects, pipeline by officer

---

## Features

✅ **Interactive Filters**: All dashboards have filters for drilling down  
✅ **Real-time Updates**: Data refreshes as you change filters  
✅ **Export Capabilities**: Download data tables as CSV  
✅ **Responsive Design**: Works on desktop and tablet  
✅ **Professional Visualizations**: Built with Plotly (interactive charts)  

---

## Screenshots for Portfolio

The dashboard is perfect for:
- **Screenshots** for your portfolio/resume
- **Screen recordings** for video portfolios
- **Live demos** during interviews
- **GitHub README** with dashboard images

---

## Customization

### Changing Colors/Theme

Edit `app.py` and modify Plotly chart colors:
```python
fig = px.bar(..., color_discrete_sequence=['#1f77b4', '#ff7f0e'])
```

### Adding New Visualizations

Add new functions in `app.py` following the pattern of existing dashboard functions.

### Modifying Data Queries

All queries are in the `load_data()` function. Modify SQL queries as needed.

---

## Troubleshooting

### Port Already in Use

If port 8501 is busy:
```bash
streamlit run app.py --server.port 8502
```

### Database Not Found

Make sure you've run:
```bash
python scripts/generate_sample_data.py
```

### Module Not Found Errors

Reinstall dependencies:
```bash
pip install -r requirements.txt
```

### Dashboard Won't Load

1. Check that database exists: `ls data/advancement_crm.db`
2. Verify data was generated: Check `data/exports/` for CSV files
3. Check Streamlit version: `streamlit --version`

---

## Deployment Options

### Local Use Only
- Run locally for demos and portfolio
- Take screenshots for documentation

### Cloud Deployment (Optional)

**Streamlit Cloud** (Free):
1. Push code to GitHub
2. Connect to Streamlit Cloud
3. Deploy automatically

**Heroku/Railway**:
- Add `Procfile` with: `web: streamlit run app.py --server.port=$PORT`
- Deploy as web app

---

## For Interviews

**When they ask:** "Can you show us a dashboard you've built?"

**You can:**
1. **Screen share** and run the dashboard live
2. **Show screenshots** from the dashboard
3. **Explain the architecture**: "I built a Streamlit dashboard that connects to a SQLite database, with three focused dashboards for campaign performance, alumni engagement, and prospect pipeline management."

**Talking Points:**
- "I built this as a complete end-to-end project—from database design to interactive visualizations"
- "The dashboard includes filters, KPIs, and export capabilities—just like what Advancement staff would need"
- "I used Plotly for interactive charts so users can drill down into the data"

---

## Next Steps

1. ✅ Run the dashboard: `./run_dashboard.sh` or `streamlit run app.py`
2. ✅ Explore all three dashboards
3. ✅ Take screenshots for your portfolio
4. ✅ Practice explaining the dashboard in interviews
5. ✅ (Optional) Deploy to Streamlit Cloud for sharing

---

## Technical Stack

- **Backend**: Python, SQLite
- **Web Framework**: Streamlit
- **Visualizations**: Plotly
- **Data Processing**: Pandas

This gives you a **complete, production-ready dashboard** you can demonstrate in interviews! 🎉

