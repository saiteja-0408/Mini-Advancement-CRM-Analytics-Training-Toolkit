#!/usr/bin/env python3
"""
Generate realistic sample data for Mini Advancement CRM
Creates constituents, gifts, engagements, and prospects
"""

import sqlite3
import random
from datetime import datetime, timedelta
from faker import Faker
import pandas as pd
import os
from pathlib import Path

# Get project root directory (parent of scripts directory)
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent

# Initialize Faker
fake = Faker()
Faker.seed(42)  # For reproducible data
random.seed(42)

# Configuration
NUM_CONSTITUENTS = 500
NUM_GIFTS = 1200
NUM_ENGAGEMENTS = 2000
NUM_PROSPECTS = 150

# GW-specific data
SCHOOLS = ['SEAS', 'CCAS', 'GWSB', 'SMHS', 'SPHHS', 'GSEHD', 'ESIA', 'CCAS', 'SEAS']
REGIONS = ['DMV', 'West Coast', 'Northeast', 'Southeast', 'Midwest', 'Southwest', 'International']
RELATIONSHIPS = ['Alumni', 'Parent', 'Friend', 'Faculty', 'Staff']
CAMPAIGNS = [
    'Scholarship Drive 2024',
    'Annual Fund 2024',
    'Engineering Excellence Campaign',
    'Student Success Initiative',
    'Research & Innovation Fund',
    'Capital Campaign Phase 2'
]
FUNDS = [
    'Engineering Scholarship Fund',
    'General Scholarship Fund',
    'Student Emergency Fund',
    'Research Fund',
    'Athletics Fund',
    'Library Fund',
    'Unrestricted'
]
ENGAGEMENT_TYPES = ['event', 'email', 'call', 'meeting', 'newsletter']
PROSPECT_STAGES = ['Discovery', 'Cultivation', 'Solicitation', 'Stewardship', 'Closed Won']

# Create data directory if it doesn't exist
data_dir = PROJECT_ROOT / 'data'
exports_dir = PROJECT_ROOT / 'data' / 'exports'
os.makedirs(data_dir, exist_ok=True)
os.makedirs(exports_dir, exist_ok=True)

# Connect to database
db_path = PROJECT_ROOT / 'data' / 'advancement_crm.db'
conn = sqlite3.connect(str(db_path))
cursor = conn.cursor()

# Read and execute schema
print("Creating database schema...")
schema_path = SCRIPT_DIR / 'create_schema.sql'
with open(schema_path, 'r') as f:
    schema = f.read()
    # Split by semicolons and execute each statement
    for statement in schema.split(';'):
        if statement.strip():
            try:
                cursor.execute(statement)
            except sqlite3.OperationalError as e:
                # Ignore "table doesn't exist" errors for DROP statements
                if 'no such table' not in str(e).lower():
                    print(f"Warning: {e}")

conn.commit()
print("Schema created successfully!")

# Generate Constituents
print(f"Generating {NUM_CONSTITUENTS} constituents...")
constituents = []
for i in range(1, NUM_CONSTITUENTS + 1):
    class_year = random.choice([None] + list(range(1970, 2024))) if random.random() > 0.1 else None
    constituents.append((
        fake.first_name(),
        fake.last_name(),
        class_year,
        random.choice(SCHOOLS),
        random.choice(REGIONS),
        random.choice(RELATIONSHIPS),
        fake.email(),
        fake.phone_number() if random.random() > 0.3 else None
    ))

cursor.executemany("""
    INSERT INTO constituents (first_name, last_name, class_year, school, region, primary_relationship, email, phone)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", constituents)
conn.commit()
print(f"✓ Created {NUM_CONSTITUENTS} constituents")

# Generate Gifts
print(f"Generating {NUM_GIFTS} gifts...")
gifts = []
start_date = datetime(2020, 1, 1)
end_date = datetime.now()

# Create gift distribution (more recent gifts, some large donors)
for i in range(NUM_GIFTS):
    constituent_id = random.randint(1, NUM_CONSTITUENTS)
    
    # Gift date (weighted toward recent)
    days_ago = random.randint(0, (end_date - start_date).days)
    if random.random() > 0.7:  # 30% chance of recent gift
        days_ago = random.randint(0, 365)
    gift_date = (end_date - timedelta(days=days_ago)).date()
    
    # Amount (log-normal distribution for realistic giving)
    base_amount = random.lognormvariate(4, 1.5)  # Mean around $50-100
    # Some large gifts
    if random.random() < 0.05:  # 5% chance of major gift
        base_amount = random.lognormvariate(7, 1)  # $1000+
    amount = round(base_amount, 2)
    
    campaign = random.choice(CAMPAIGNS) if random.random() > 0.2 else None
    fund = random.choice(FUNDS)
    payment_method = random.choice(['Credit Card', 'Check', 'Wire Transfer', 'Stock', 'Online'])
    fiscal_year = gift_date.year if gift_date.month >= 7 else gift_date.year - 1
    
    gifts.append((
        constituent_id,
        gift_date,
        amount,
        campaign,
        fund,
        payment_method,
        fiscal_year
    ))

cursor.executemany("""
    INSERT INTO gifts (constituent_id, gift_date, amount, campaign, fund, payment_method, fiscal_year)
    VALUES (?, ?, ?, ?, ?, ?, ?)
""", gifts)
conn.commit()
print(f"✓ Created {NUM_GIFTS} gifts")

# Generate Engagements
print(f"Generating {NUM_ENGAGEMENTS} engagements...")
engagements = []
for i in range(NUM_ENGAGEMENTS):
    constituent_id = random.randint(1, NUM_CONSTITUENTS)
    engagement_type = random.choice(ENGAGEMENT_TYPES)
    
    # Engagement date (recent engagements more likely)
    days_ago = random.randint(0, 730)  # Last 2 years
    if random.random() > 0.6:  # 40% chance of recent
        days_ago = random.randint(0, 90)
    engagement_date = (end_date - timedelta(days=days_ago)).date()
    
    # Engagement score (higher for meetings/events)
    if engagement_type in ['meeting', 'event']:
        engagement_score = random.choices([3, 4, 5], weights=[20, 40, 40])[0]
    else:
        engagement_score = random.choices([1, 2, 3, 4, 5], weights=[10, 20, 30, 30, 10])[0]
    
    descriptions = {
        'event': ['Alumni Reunion', 'Homecoming', 'Networking Event', 'Campus Tour', 'Scholarship Dinner'],
        'email': ['Newsletter', 'Campaign Appeal', 'Event Invitation', 'Thank You Message'],
        'call': ['Thank You Call', 'Cultivation Call', 'Solicitation Call', 'Stewardship Call'],
        'meeting': ['One-on-One Meeting', 'Campus Visit', 'Virtual Meeting', 'Coffee Meeting'],
        'newsletter': ['Monthly Newsletter', 'Annual Report', 'Impact Story']
    }
    description = random.choice(descriptions.get(engagement_type, ['Engagement']))
    
    engagements.append((
        constituent_id,
        engagement_type,
        engagement_date,
        engagement_score,
        description
    ))

cursor.executemany("""
    INSERT INTO engagements (constituent_id, engagement_type, engagement_date, engagement_score, description)
    VALUES (?, ?, ?, ?, ?)
""", engagements)
conn.commit()
print(f"✓ Created {NUM_ENGAGEMENTS} engagements")

# Generate Prospects (major gift pipeline)
print(f"Generating {NUM_PROSPECTS} prospects...")
prospects = []
# Select constituents who have given before (more likely to be prospects)
donor_ids = cursor.execute("SELECT DISTINCT constituent_id FROM gifts").fetchall()
donor_ids = [row[0] for row in donor_ids]

for i in range(NUM_PROSPECTS):
    # 80% chance of selecting a donor, 20% chance of any constituent
    if random.random() < 0.8 and donor_ids:
        constituent_id = random.choice(donor_ids)
    else:
        constituent_id = random.randint(1, NUM_CONSTITUENTS)
    
    stage = random.choice(PROSPECT_STAGES)
    
    # Ask amount based on stage and past giving
    past_giving = cursor.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM gifts WHERE constituent_id = ?",
        (constituent_id,)
    ).fetchone()[0]
    
    if past_giving > 0:
        ask_amount = round(past_giving * random.uniform(1.5, 5.0), 2)
    else:
        ask_amount = round(random.lognormvariate(6, 1), 2)  # $500-5000 range
    
    # Expected close date (further out for earlier stages)
    if stage == 'Discovery':
        days_ahead = random.randint(180, 540)
    elif stage == 'Cultivation':
        days_ahead = random.randint(90, 270)
    elif stage == 'Solicitation':
        days_ahead = random.randint(30, 120)
    else:
        days_ahead = random.randint(0, 60)
    
    expected_close_date = (end_date + timedelta(days=days_ahead)).date()
    
    # Probability based on stage
    probability_map = {
        'Discovery': (10, 30),
        'Cultivation': (30, 60),
        'Solicitation': (60, 85),
        'Stewardship': (85, 95),
        'Closed Won': (100, 100)
    }
    probability = random.randint(*probability_map[stage])
    
    assigned_officer = fake.name()
    
    # Last contact date
    last_contact_days = random.randint(0, 180)
    last_contact_date = (end_date - timedelta(days=last_contact_days)).date()
    
    notes = random.choice([
        'Initial meeting scheduled',
        'Follow-up needed',
        'Interested in scholarship naming opportunity',
        'Prefers email communication',
        'Cultivation in progress'
    ])
    
    prospects.append((
        constituent_id,
        stage,
        ask_amount,
        expected_close_date,
        probability,
        assigned_officer,
        last_contact_date,
        notes
    ))

cursor.executemany("""
    INSERT INTO prospects (constituent_id, stage, ask_amount, expected_close_date, probability, assigned_officer, last_contact_date, notes)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", prospects)
conn.commit()
print(f"✓ Created {NUM_PROSPECTS} prospects")

# Export to CSV for BI tools
print("\nExporting data to CSV files...")

tables = ['constituents', 'gifts', 'engagements', 'prospects']
for table in tables:
    df = pd.read_sql_query(f"SELECT * FROM {table}", conn)
    csv_path = exports_dir / f"{table}.csv"
    df.to_csv(str(csv_path), index=False)
    print(f"✓ Exported {table} ({len(df)} rows) to {csv_path}")

# Export views as well
views = ['vw_active_donors', 'vw_campaign_performance', 'vw_constituent_giving_summary', 'vw_engagement_summary']
for view in views:
    try:
        df = pd.read_sql_query(f"SELECT * FROM {view}", conn)
        csv_path = exports_dir / f"{view}.csv"
        df.to_csv(str(csv_path), index=False)
        print(f"✓ Exported {view} ({len(df)} rows) to {csv_path}")
    except:
        pass

conn.close()

print("\n" + "="*50)
print("Data generation complete!")
print(f"Database: {db_path}")
print(f"CSV exports: {exports_dir}")
print("="*50)
print("\nNext steps:")
print("1. Open Power BI Desktop or Tableau")
print(f"2. Connect to {exports_dir}/*.csv files")
print("3. Build your dashboards using the documentation in docs/")

