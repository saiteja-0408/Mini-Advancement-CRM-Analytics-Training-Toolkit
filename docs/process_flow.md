# Advancement Data Pipeline Process Flow

**Version:** 1.0  
**Last Updated:** 2024  
**Purpose:** Document how data flows from source systems to end-user dashboards.

---

## Overview

This document describes the data pipeline architecture for Advancement analytics, from source CRM data to reporting dashboards.

---

## High-Level Process Flow

```
┌─────────────────┐
│  Source Systems │
│  (Ellucian CRM) │
└────────┬────────┘
         │
         │ Daily Extract
         ▼
┌─────────────────┐
│  Staging Area   │
│  (Raw Data)     │
└────────┬────────┘
         │
         │ ETL Process
         │ (Nightly)
         ▼
┌─────────────────┐
│  Reporting DB   │
│  (Cleaned/      │
│   Transformed)  │
└────────┬────────┘
         │
         │ Direct Connection
         ▼
┌─────────────────┐
│  BI Tools       │
│  (Power BI /    │
│   Tableau)      │
└────────┬────────┘
         │
         │ Published Dashboards
         ▼
┌─────────────────┐
│  End Users      │
│  (Advancement   │
│   Staff)        │
└─────────────────┘
```

---

## Detailed Process Steps

### 1. Source Systems

**System:** Ellucian Advance (or similar CRM)  
**Owner:** Advancement Operations / IT  
**Data Types:**
- Constituent records
- Gift transactions
- Engagement activities
- Prospect records

**Update Frequency:** Real-time (as transactions occur)

---

### 2. Data Extraction

**Process:** Automated nightly extract  
**Method:** SQL queries against CRM database  
**Schedule:** 11:00 PM daily  
**Output:** Flat files (CSV) or direct database connection

**Extracted Tables:**
- `constituents`
- `gifts`
- `engagements`
- `prospects`

**Responsibility:** IT / Database Administrator

---

### 3. Staging Area

**Location:** Dedicated database schema or file storage  
**Purpose:** Temporary storage for raw extracted data  
**Retention:** 30 days (for troubleshooting)

**Data Quality Checks:**
- Record count validation
- Date range validation
- Null value checks

**Responsibility:** Advancement Analytics team

---

### 4. ETL Process (Extract, Transform, Load)

**Schedule:** Nightly, after data extraction (12:00 AM)  
**Tool:** Python scripts / SQL stored procedures  
**Duration:** ~15-30 minutes

#### Transformation Steps:

1. **Data Cleaning**
   - Remove duplicate records
   - Standardize date formats
   - Handle null values
   - Validate data types

2. **Data Enrichment**
   - Calculate fiscal year from gift dates
   - Derive engagement scores
   - Add calculated fields (lifetime giving, etc.)

3. **Data Aggregation**
   - Create summary views
   - Pre-calculate common metrics
   - Build dimensional tables

4. **Data Validation**
   - Compare record counts to previous day
   - Check for data anomalies
   - Validate business rules

**Responsibility:** Advancement Analytics team

---

### 5. Reporting Database

**System:** SQL Server / PostgreSQL (production)  
**Purpose:** Clean, transformed data optimized for reporting  
**Update Frequency:** Daily (after ETL completes)

**Key Components:**
- Base tables (constituents, gifts, engagements, prospects)
- Aggregated views (campaign performance, engagement summary)
- Calculated metrics (lifetime giving, active donors)

**Access:** Read-only for BI tools and reporting queries

**Responsibility:** Advancement Analytics team / IT

---

### 6. BI Tools Connection

**Tools:** Power BI Desktop / Tableau Desktop  
**Connection Type:** Direct query or import (depending on data size)

**Refresh Schedule:**
- **Power BI:** Scheduled refresh (matches dashboard schedule)
- **Tableau:** Live connection or extract refresh

**Data Models:**
- Star schema design
- Relationships between tables
- Calculated measures

**Responsibility:** Advancement Analytics team

---

### 7. Dashboard Publishing

**Platform:** Power BI Service / Tableau Server  
**Access:** Advancement staff (via SSO/login)

**Refresh Schedule:**
- Campaign Performance: Monthly (1st of month)
- Alumni Engagement: Quarterly (1st of quarter)
- Prospect Pipeline: Weekly (Mondays)

**Responsibility:** Advancement Analytics team

---

## Data Ownership & Responsibilities

| Component | Owner | Responsibility |
|-----------|-------|----------------|
| Source CRM Data | Advancement Operations | Data entry, data quality |
| Data Extraction | IT / DBA | Automated extract jobs |
| ETL Process | Advancement Analytics | Transformation logic, validation |
| Reporting Database | IT / Advancement Analytics | Database maintenance, performance |
| BI Tools | Advancement Analytics | Dashboard development, maintenance |
| End User Support | Advancement Analytics | Training, troubleshooting |

---

## Error Handling & Monitoring

### Error Detection

1. **ETL Failures**
   - Automated email alerts to Analytics team
   - Log file review
   - Dashboard shows "Last Updated" timestamp

2. **Data Quality Issues**
   - Validation checks flag anomalies
   - Manual review process
   - Data correction workflow

3. **Refresh Failures**
   - BI tool notifications
   - Fallback to previous refresh

### Monitoring

- **Daily:** ETL job status check
- **Weekly:** Dashboard refresh verification
- **Monthly:** Data quality audit
- **Quarterly:** Process review and optimization

---

## Change Management

### Process Changes

1. **Request:** Submit change request to Analytics team
2. **Review:** Impact analysis and approval
3. **Testing:** Test in development environment
4. **Deployment:** Deploy to production
5. **Documentation:** Update this document

### Data Model Changes

- New fields require data dictionary update
- Schema changes require ETL script updates
- Dashboard updates may be needed

---

## Performance Considerations

### Optimization Strategies

1. **Indexing:** Key fields indexed for query performance
2. **Aggregation:** Pre-calculated summaries reduce query time
3. **Partitioning:** Large tables partitioned by date
4. **Caching:** BI tools cache frequently accessed data

### Typical Performance

- **ETL Process:** 15-30 minutes
- **Dashboard Refresh:** 2-5 minutes
- **User Query Response:** < 3 seconds

---

## Backup & Recovery

### Backup Schedule

- **Reporting Database:** Daily full backup
- **Staging Area:** Weekly backup
- **Dashboard Definitions:** Version controlled

### Recovery Process

- Restore from most recent backup
- Re-run ETL for missing date ranges
- Re-publish dashboards if needed

---

## Future Enhancements

Planned improvements:
- Real-time data streaming (vs nightly batch)
- Automated data quality dashboards
- Self-service data refresh for power users
- API access for external tools

---

## Questions?

For questions about the data pipeline or to request changes, contact the Advancement Analytics team.

