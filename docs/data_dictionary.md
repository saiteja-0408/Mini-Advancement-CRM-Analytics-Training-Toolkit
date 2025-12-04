# Advancement Data Dictionary

**Version:** 1.0  
**Last Updated:** 2024  
**Purpose:** Standard definitions for key fields and metrics used across Advancement reporting and analytics.

---

## Core Entities

### Constituents

**Definition:** Any individual with a relationship to the university (alumni, parents, friends, faculty, staff).

**Key Fields:**
- `constituent_id`: Unique identifier for each constituent
- `class_year`: Graduation year (if applicable)
- `school`: Primary school/college affiliation (SEAS, CCAS, GWSB, etc.)
- `region`: Geographic region for segmentation
- `primary_relationship`: Primary relationship type (Alumni, Parent, Friend, Faculty, Staff)

---

### Gifts

**Definition:** All monetary contributions to the university.

**Key Fields:**
- `gift_id`: Unique identifier for each gift
- `gift_date`: Date the gift was received
- `amount`: Gift amount in dollars
- `campaign`: Associated fundraising campaign
- `fund`: Designated fund for the gift
- `fiscal_year`: Fiscal year in which gift was recorded (FY starts July 1)

---

### Engagements

**Definition:** All interactions and touchpoints with constituents (events, emails, calls, meetings).

**Key Fields:**
- `engagement_type`: Type of engagement (event, email, call, meeting, newsletter)
- `engagement_date`: Date of the engagement
- `engagement_score`: Quality/importance score (1-5 scale)
  - 1-2: Low engagement (e.g., newsletter open)
  - 3: Moderate engagement (e.g., event attendance)
  - 4-5: High engagement (e.g., one-on-one meeting, major event attendance)

---

### Prospects

**Definition:** Constituents identified for major gift cultivation and solicitation.

**Key Fields:**
- `stage`: Current stage in the pipeline (Discovery, Cultivation, Solicitation, Stewardship, Closed Won)
- `ask_amount`: Proposed gift amount
- `expected_close_date`: Projected date for gift commitment
- `probability`: Likelihood of closing (0-100%)
- `assigned_officer`: Major gifts officer responsible for the prospect

---

## Key Metrics & Definitions

### Active Donor

**Definition:** Constituent with ≥1 gift in the last 24 months.

**Calculation:**
```sql
SELECT DISTINCT constituent_id
FROM gifts
WHERE gift_date >= date('now', '-24 months')
```

**Use Case:** Identify current donor base for campaign targeting and stewardship.

---

### Lifetime Giving

**Definition:** Total sum of all gifts from a constituent, regardless of date.

**Calculation:**
```sql
SELECT constituent_id, SUM(amount) as lifetime_giving
FROM gifts
GROUP BY constituent_id
```

**Use Case:** Major gift qualification, donor recognition levels.

---

### Engaged Alumni

**Definition:** Alumni with engagement_score ≥ 3 in the last 12 months.

**Calculation:**
```sql
SELECT DISTINCT c.constituent_id
FROM constituents c
INNER JOIN engagements e ON c.constituent_id = e.constituent_id
WHERE c.primary_relationship = 'Alumni'
  AND e.engagement_score >= 3
  AND e.engagement_date >= date('now', '-12 months')
```

**Use Case:** Identify alumni who are active but may not be giving (cultivation opportunity).

---

### Campaign Revenue

**Definition:** Sum of gift amounts for a specific campaign within a date range.

**Calculation:**
```sql
SELECT campaign, SUM(amount) as campaign_revenue
FROM gifts
WHERE campaign = 'Campaign Name'
  AND gift_date BETWEEN 'start_date' AND 'end_date'
GROUP BY campaign
```

**Use Case:** Track campaign performance against goals.

---

### Average Gift Size

**Definition:** Mean gift amount for a given population (campaign, school, fiscal year, etc.).

**Calculation:**
```sql
SELECT AVG(amount) as avg_gift_size
FROM gifts
WHERE [filters]
```

**Use Case:** Benchmark giving patterns, identify trends.

---

### Donor Count

**Definition:** Number of unique constituents who have made at least one gift.

**Calculation:**
```sql
SELECT COUNT(DISTINCT constituent_id) as donor_count
FROM gifts
WHERE [filters]
```

**Use Case:** Measure donor base size, growth metrics.

---

### Pipeline Value

**Definition:** Sum of ask_amount × probability for all active prospects.

**Calculation:**
```sql
SELECT SUM(ask_amount * probability / 100.0) as pipeline_value
FROM prospects
WHERE stage != 'Closed Won'
```

**Use Case:** Forecast future revenue, resource planning.

---

### Fiscal Year

**Definition:** University fiscal year runs July 1 - June 30.

**Examples:**
- Gift on August 15, 2024 → FY 2025
- Gift on May 10, 2024 → FY 2024

**Use Case:** All official reporting and goal tracking uses fiscal year.

---

## Data Quality Notes

### Null Values

- `class_year`: NULL indicates non-alumni (parent, friend, etc.)
- `campaign`: NULL indicates non-campaign gift (general annual fund, etc.)
- `engagement_score`: NULL indicates engagement not yet scored

### Date Ranges

- **Gift Date:** Actual date gift was received (not pledge date)
- **Engagement Date:** Date interaction occurred
- **Expected Close Date:** Projected date for prospect commitment

### Amounts

- All amounts in USD
- Negative amounts should not exist (refunds handled separately)
- Minimum gift amount: $1.00

---

## Common Reporting Dimensions

### Time Periods
- Fiscal Year
- Calendar Year
- Quarter
- Month
- Last 12 Months (Rolling)
- Last 24 Months (Rolling)

### Segmentation
- School/College
- Region
- Class Year (Decade: 1970s, 1980s, etc.)
- Primary Relationship
- Giving Level (e.g., <$100, $100-$999, $1K-$10K, $10K+)

---

## Questions?

For questions about data definitions or to request new metrics, contact the Advancement Analytics team.

