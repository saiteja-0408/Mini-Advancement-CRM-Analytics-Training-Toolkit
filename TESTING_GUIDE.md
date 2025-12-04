# Testing Guide: Mini Advancement CRM Analytics & Training Toolkit

This guide will help you verify that all components of the project are working correctly.

---

## Quick Test (5 minutes)

### Step 1: Test Data Generation

```bash
# Activate virtual environment (if using one)
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run the data generation script
python scripts/generate_sample_data.py
```

**Expected Output:**
- ✅ Schema created successfully
- ✅ Created 500 constituents
- ✅ Created 1,200 gifts
- ✅ Created 2,000 engagements
- ✅ Created 150 prospects
- ✅ Exported CSV files to data/exports/

**If errors occur:**
- Check that you've installed dependencies: `pip install -r requirements.txt`
- Verify Python version (3.7+): `python --version`

---

### Step 2: Verify Database

```bash
# Run the test script
python scripts/test_database.py
```

**Expected Output:**
- ✅ Database connection successful
- ✅ All tables exist
- ✅ All views exist
- ✅ Data counts match expectations
- ✅ Sample queries return results

---

### Step 3: Check CSV Exports

```bash
# List exported files
ls -lh data/exports/

# Or on Windows:
dir data\exports
```

**Expected Files:**
- `constituents.csv`
- `gifts.csv`
- `engagements.csv`
- `prospects.csv`
- `vw_active_donors.csv`
- `vw_campaign_performance.csv`
- `vw_constituent_giving_summary.csv`
- `vw_engagement_summary.csv`

**Verify file sizes:**
- Files should not be empty (0 bytes)
- `gifts.csv` should be largest (~100-200 KB)
- `constituents.csv` should be ~50-100 KB

---

## Detailed Testing

### Test 1: Database Schema

**What to test:** Verify all tables and views are created correctly.

```bash
# Connect to database
sqlite3 data/advancement_crm.db

# List all tables
.tables

# Expected output:
# constituents  engagements  gifts  prospects

# List all views
.schema

# Exit
.quit
```

**Or use Python:**
```python
import sqlite3
conn = sqlite3.connect('data/advancement_crm.db')
cursor = conn.cursor()

# Check tables
tables = cursor.execute("""
    SELECT name FROM sqlite_master 
    WHERE type='table' AND name NOT LIKE 'sqlite_%'
""").fetchall()
print("Tables:", [t[0] for t in tables])

# Check views
views = cursor.execute("""
    SELECT name FROM sqlite_master 
    WHERE type='view'
""").fetchall()
print("Views:", [v[0] for v in views])
```

---

### Test 2: Data Quality

**What to test:** Verify data is realistic and relationships are correct.

```sql
-- Test 1: Check record counts
SELECT 
    (SELECT COUNT(*) FROM constituents) as constituents,
    (SELECT COUNT(*) FROM gifts) as gifts,
    (SELECT COUNT(*) FROM engagements) as engagements,
    (SELECT COUNT(*) FROM prospects) as prospects;

-- Expected: ~500, ~1200, ~2000, ~150

-- Test 2: Verify foreign key relationships
SELECT COUNT(*) as orphaned_gifts
FROM gifts g
LEFT JOIN constituents c ON g.constituent_id = c.constituent_id
WHERE c.constituent_id IS NULL;

-- Expected: 0 (no orphaned records)

-- Test 3: Check date ranges
SELECT 
    MIN(gift_date) as earliest_gift,
    MAX(gift_date) as latest_gift,
    COUNT(*) as total_gifts
FROM gifts;

-- Expected: Dates between 2020 and today

-- Test 4: Verify engagement scores
SELECT 
    engagement_type,
    MIN(engagement_score) as min_score,
    MAX(engagement_score) as max_score,
    AVG(engagement_score) as avg_score
FROM engagements
GROUP BY engagement_type;

-- Expected: Scores between 1-5

-- Test 5: Check campaign performance view
SELECT * FROM vw_campaign_performance LIMIT 5;

-- Expected: Summary data with totals and averages
```

---

### Test 3: Sample Queries

**What to test:** Verify common reporting queries work.

```sql
-- Query 1: Top 10 donors by lifetime giving
SELECT 
    c.first_name || ' ' || c.last_name as name,
    c.school,
    SUM(g.amount) as lifetime_giving,
    COUNT(g.gift_id) as gift_count
FROM constituents c
JOIN gifts g ON c.constituent_id = g.constituent_id
GROUP BY c.constituent_id
ORDER BY lifetime_giving DESC
LIMIT 10;

-- Query 2: Campaign performance
SELECT 
    campaign,
    COUNT(DISTINCT constituent_id) as donors,
    SUM(amount) as total_raised,
    AVG(amount) as avg_gift
FROM gifts
WHERE campaign IS NOT NULL
GROUP BY campaign
ORDER BY total_raised DESC;

-- Query 3: Engaged but not giving
SELECT 
    c.first_name || ' ' || c.last_name as name,
    c.region,
    AVG(e.engagement_score) as avg_engagement,
    COUNT(e.engagement_id) as engagement_count
FROM constituents c
JOIN engagements e ON c.constituent_id = e.constituent_id
LEFT JOIN gifts g ON c.constituent_id = g.constituent_id
WHERE g.gift_id IS NULL
  AND e.engagement_score >= 3
GROUP BY c.constituent_id
ORDER BY avg_engagement DESC
LIMIT 10;

-- Query 4: Pipeline value by stage
SELECT 
    stage,
    COUNT(*) as prospect_count,
    SUM(ask_amount) as total_ask,
    SUM(ask_amount * probability / 100.0) as weighted_value
FROM prospects
GROUP BY stage
ORDER BY 
    CASE stage
        WHEN 'Discovery' THEN 1
        WHEN 'Cultivation' THEN 2
        WHEN 'Solicitation' THEN 3
        WHEN 'Stewardship' THEN 4
        WHEN 'Closed Won' THEN 5
    END;
```

---

### Test 4: CSV File Validation

**What to test:** Verify CSV files can be imported into BI tools.

**Using Python:**
```python
import pandas as pd
import os

# Check all CSV files
csv_dir = 'data/exports'
files = [f for f in os.listdir(csv_dir) if f.endswith('.csv')]

for file in files:
    path = os.path.join(csv_dir, file)
    df = pd.read_csv(path)
    print(f"{file}: {len(df)} rows, {len(df.columns)} columns")
    print(f"  Columns: {list(df.columns)[:5]}...")  # First 5 columns
    print(f"  Sample data types: {df.dtypes.to_dict()}")
    print()
```

**Expected Output:**
- All files readable
- No encoding errors
- Reasonable row counts
- Proper column names

---

### Test 5: Power BI / Tableau Import

**What to test:** Verify CSV files work in BI tools.

**Power BI:**
1. Open Power BI Desktop
2. Get Data → Text/CSV
3. Select `data/exports/constituents.csv`
4. Verify preview shows data correctly
5. Click "Load"
6. Check that data appears in Fields pane

**Tableau:**
1. Open Tableau Desktop
2. Connect → Text file
3. Select `data/exports/gifts.csv`
4. Drag to canvas
5. Verify data appears in Data Source tab

**Success Criteria:**
- ✅ Files import without errors
- ✅ Column names are preserved
- ✅ Data types are correct (dates, numbers, text)
- ✅ Relationships can be created between tables

---

## Automated Test Script

Run the comprehensive test script:

```bash
python scripts/test_database.py
```

This will automatically test:
- Database connection
- Table existence
- View existence
- Data counts
- Data quality checks
- Sample queries
- CSV file validation

---

## Troubleshooting

### Issue: "Module not found" error

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Database file not found

**Solution:**
- Make sure you're in the project root directory
- Run the data generation script first: `python scripts/generate_sample_data.py`

### Issue: CSV files are empty

**Solution:**
- Check that the data generation script completed successfully
- Verify the `data/exports/` directory exists
- Re-run the generation script

### Issue: Foreign key errors

**Solution:**
- This shouldn't happen with the current script
- If it does, delete the database and re-run: `rm data/advancement_crm.db && python scripts/generate_sample_data.py`

### Issue: Dates are wrong format

**Solution:**
- SQLite stores dates as TEXT in 'YYYY-MM-DD' format
- BI tools should auto-detect this, but you may need to convert in Power Query/Tableau

---

## Performance Benchmarks

Expected performance on a typical laptop:

- **Data Generation:** 10-30 seconds
- **Database Size:** ~2-5 MB
- **CSV Export:** < 5 seconds
- **Query Performance:** < 1 second for most queries
- **BI Tool Import:** < 10 seconds per file

---

## Next Steps After Testing

Once all tests pass:

1. ✅ Build your dashboards in Power BI/Tableau
2. ✅ Review the documentation in `docs/`
3. ✅ Practice explaining the project (see `PROJECT_SUMMARY.md`)
4. ✅ Update your resume with bullet points from `RESUME_BULLET.md`

---

## Questions?

If tests fail or you encounter issues:
1. Check error messages carefully
2. Verify Python version (3.7+)
3. Ensure all dependencies are installed
4. Review the README.md for setup instructions

