# Advancement Reporting Catalog

**Version:** 1.0  
**Last Updated:** 2024  
**Purpose:** Documentation of all available dashboards and reports for Advancement staff.

---

## Dashboard 1: Campaign & Gift Performance

**Report Name:** Campaign Performance Overview  
**Tool:** Power BI / Tableau  
**Data Source:** `gifts` table, `vw_campaign_performance` view

### Audience
- AVP Advancement
- Campaign Directors
- Development Leadership
- Finance/Advancement Operations

### Cadence
- **Monthly:** Automated refresh on 1st of month
- **Ad-hoc:** Self-service available anytime

### Key Questions Answered
1. Which campaigns are performing above/below goal?
2. Which schools/regions are most responsive to campaigns?
3. What is the year-over-year trend in giving?
4. What is the average gift size by campaign?
5. How many donors are giving to each campaign?

### Dashboard Components

#### Visualizations
1. **Campaign Revenue by Fiscal Year** (Bar Chart)
   - X-axis: Fiscal Year
   - Y-axis: Total Revenue
   - Color: Campaign
   - Shows: Multi-year campaign performance

2. **Revenue by School** (Horizontal Bar Chart)
   - X-axis: Total Revenue
   - Y-axis: School
   - Color: Campaign
   - Shows: Which schools are most engaged

3. **Revenue by Region** (Map or Bar Chart)
   - Geographic breakdown of giving
   - Shows: Regional giving patterns

4. **Donor Count & Average Gift Size** (Table)
   - Campaign | Donor Count | Total Revenue | Avg Gift Size
   - Shows: Campaign efficiency metrics

5. **Year-over-Year Trend** (Line Chart)
   - X-axis: Month
   - Y-axis: Total Revenue
   - Multiple lines: Current Year vs Previous Year
   - Shows: Growth trends

#### Filters
- Fiscal Year (multi-select)
- Campaign (multi-select)
- School (multi-select)
- Region (multi-select)
- Date Range (custom)

#### Key Metrics (KPI Cards)
- Total Revenue (Current Period)
- Donor Count
- Average Gift Size
- % Change vs Previous Period

### How to Use
1. Select fiscal year(s) of interest
2. Filter by campaign(s) if analyzing specific campaigns
3. Use school/region filters to drill into specific segments
4. Hover over charts for detailed tooltips
5. Click on chart elements to cross-filter other visuals

### Common Use Cases
- **Monthly Campaign Review:** Review all campaigns for current fiscal year
- **School Comparison:** Compare giving across schools for same campaign
- **Goal Tracking:** Compare actual vs goal by campaign

---

## Dashboard 2: Alumni Engagement & Giving

**Report Name:** Alumni Engagement Analysis  
**Tool:** Power BI / Tableau  
**Data Source:** `constituents`, `gifts`, `engagements` tables, `vw_engagement_summary` view

### Audience
- Alumni Relations
- Development Officers
- Campaign Managers
- Advancement Strategy

### Cadence
- **Quarterly:** Automated refresh
- **Ad-hoc:** Self-service available anytime

### Key Questions Answered
1. Which alumni segments have high engagement but low giving?
2. What is the correlation between engagement score and giving?
3. Which regions/class years are most engaged?
4. What types of engagements drive giving?
5. Who are our "engaged but not giving" prospects?

### Dashboard Components

#### Visualizations
1. **Engagement Score vs Lifetime Giving** (Scatter Plot)
   - X-axis: Average Engagement Score
   - Y-axis: Lifetime Giving
   - Color: Region or School
   - Size: Number of Engagements
   - Shows: Correlation between engagement and giving

2. **Engagement by Region** (Stacked Bar Chart)
   - X-axis: Region
   - Y-axis: Count of Engagements
   - Stack: Engagement Type
   - Shows: Regional engagement patterns

3. **Engagement by Class Year Decade** (Area Chart)
   - X-axis: Class Year Decade (1970s, 1980s, etc.)
   - Y-axis: Average Engagement Score
   - Shows: Which generations are most engaged

4. **Engaged But Not Giving** (Table)
   - Columns: Name | Region | School | Engagement Score | Last Engagement Date
   - Filtered: Engagement Score ≥ 3, Lifetime Giving = 0
   - Shows: Cultivation opportunities

5. **Engagement Type Distribution** (Pie Chart)
   - Shows: Breakdown of event vs email vs call vs meeting
   - Shows: Engagement mix

#### Filters
- Region (multi-select)
- School (multi-select)
- Class Year Range
- Engagement Score Range
- Engagement Type (multi-select)
- Date Range (last 12/24 months)

#### Key Metrics (KPI Cards)
- Total Engaged Alumni (Score ≥ 3)
- Average Engagement Score
- Engagement-to-Giving Conversion Rate
- High Engagement, Low Giving Count

### How to Use
1. Start with broad view (all regions, all schools)
2. Identify segments with high engagement but low giving
3. Drill into specific regions/schools for action items
4. Export "Engaged But Not Giving" table for outreach lists
5. Use engagement type filter to analyze specific touchpoints

### Common Use Cases
- **Cultivation Planning:** Identify alumni to prioritize for next campaign
- **Engagement Strategy:** Understand which engagement types drive giving
- **Segment Analysis:** Compare engagement patterns across regions/class years

---

## Dashboard 3: Prospect Pipeline View

**Report Name:** Major Gift Pipeline Dashboard  
**Tool:** Power BI / Tableau  
**Data Source:** `prospects` table, `vw_constituent_giving_summary` view

### Audience
- Major Gifts Officers
- AVP Advancement
- Development Leadership
- Campaign Directors

### Cadence
- **Weekly:** Automated refresh (Mondays)
- **Ad-hoc:** Self-service available anytime

### Key Questions Answered
1. What is the total pipeline value by stage?
2. Which prospects are closest to closing?
3. What is the expected revenue by month/quarter?
4. Which officers have the largest pipelines?
5. Which prospects need immediate attention?

### Dashboard Components

#### Visualizations
1. **Pipeline by Stage** (Funnel Chart)
   - Stages: Discovery → Cultivation → Solicitation → Stewardship → Closed Won
   - Value: Sum of (Ask Amount × Probability)
   - Shows: Pipeline health and flow

2. **Expected Revenue by Month** (Line Chart)
   - X-axis: Month
   - Y-axis: Expected Revenue (Ask × Probability)
   - Color: Stage
   - Shows: Revenue forecast timeline

3. **Top Prospects** (Table)
   - Columns: Name | Stage | Ask Amount | Probability | Expected Close Date | Last Contact | Officer
   - Sorted: By Expected Revenue (Ask × Probability)
   - Shows: Highest-value prospects

4. **Pipeline by Officer** (Horizontal Bar Chart)
   - X-axis: Pipeline Value
   - Y-axis: Assigned Officer
   - Color: Stage
   - Shows: Officer workload and performance

5. **Probability Distribution** (Histogram)
   - X-axis: Probability Range (0-20%, 21-40%, etc.)
   - Y-axis: Count of Prospects
   - Shows: Pipeline quality (more high-probability = better)

#### Filters
- Stage (multi-select)
- Assigned Officer (multi-select)
- Expected Close Date Range
- Probability Range
- School (from constituent)
- Region (from constituent)

#### Key Metrics (KPI Cards)
- Total Pipeline Value
- Weighted Pipeline Value (Ask × Probability)
- Prospects in Solicitation Stage
- Average Days to Close

### How to Use
1. Review overall pipeline health (funnel chart)
2. Check expected revenue timeline (line chart)
3. Identify top prospects needing attention (table)
4. Filter by officer to review individual portfolios
5. Export prospect lists for outreach planning

### Common Use Cases
- **Weekly Pipeline Review:** Check pipeline health and identify blockers
- **Officer Management:** Review individual officer portfolios
- **Forecast Planning:** Use expected revenue chart for budget planning
- **Prospect Prioritization:** Export top prospects for immediate outreach

---

## Data Refresh Schedule

| Dashboard | Refresh Frequency | Refresh Time | Data Source |
|-----------|------------------|--------------|-------------|
| Campaign Performance | Monthly | 1st of month, 6 AM | Production CRM |
| Alumni Engagement | Quarterly | 1st of quarter, 6 AM | Production CRM |
| Prospect Pipeline | Weekly | Mondays, 6 AM | Production CRM |

**Note:** All dashboards support manual refresh for ad-hoc analysis.

---

## Access & Permissions

### Who Can Access
- All Advancement staff have view access
- Development Officers have access to all dashboards
- Finance/Operations have access to Campaign Performance

### Export Capabilities
- All dashboards support export to Excel/CSV
- Table views can be exported for mailing lists
- PDF export available for presentations

---

## Support & Training

- **Quick Start Guide:** See `docs/quick_start_guide.md`
- **Data Questions:** Contact Advancement Analytics team
- **Technical Issues:** Contact IT Help Desk
- **Training Requests:** Contact Advancement Analytics team

---

## Future Enhancements

Planned additions:
- Real-time gift processing dashboard
- Stewardship activity tracking
- Volunteer engagement metrics
- Event attendance analysis

