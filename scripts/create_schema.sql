-- Mini Advancement CRM Database Schema
-- SQLite compatible

-- Drop tables if they exist (for clean rebuilds)
DROP TABLE IF EXISTS prospects;
DROP TABLE IF EXISTS engagements;
DROP TABLE IF EXISTS gifts;
DROP TABLE IF EXISTS constituents;

-- 1. CONSTITUENTS TABLE
-- Core donor/alumni/parent records
CREATE TABLE constituents (
    constituent_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    class_year INTEGER,
    school TEXT,
    region TEXT,
    primary_relationship TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    created_date DATE DEFAULT (date('now'))
);

-- 2. GIFTS TABLE
-- All donation records
CREATE TABLE gifts (
    gift_id INTEGER PRIMARY KEY AUTOINCREMENT,
    constituent_id INTEGER NOT NULL,
    gift_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    campaign TEXT,
    fund TEXT,
    payment_method TEXT,
    fiscal_year INTEGER,
    created_date DATE DEFAULT (date('now')),
    FOREIGN KEY (constituent_id) REFERENCES constituents(constituent_id)
);

-- 3. ENGAGEMENTS TABLE
-- Events, emails, calls, meetings
CREATE TABLE engagements (
    engagement_id INTEGER PRIMARY KEY AUTOINCREMENT,
    constituent_id INTEGER NOT NULL,
    engagement_type TEXT NOT NULL,
    engagement_date DATE NOT NULL,
    engagement_score INTEGER CHECK(engagement_score BETWEEN 1 AND 5),
    description TEXT,
    created_date DATE DEFAULT (date('now')),
    FOREIGN KEY (constituent_id) REFERENCES constituents(constituent_id)
);

-- 4. PROSPECTS TABLE
-- Major gift pipeline
CREATE TABLE prospects (
    prospect_id INTEGER PRIMARY KEY AUTOINCREMENT,
    constituent_id INTEGER NOT NULL,
    stage TEXT NOT NULL,
    ask_amount DECIMAL(10, 2),
    expected_close_date DATE,
    probability INTEGER CHECK(probability BETWEEN 0 AND 100),
    assigned_officer TEXT,
    last_contact_date DATE,
    notes TEXT,
    created_date DATE DEFAULT (date('now')),
    FOREIGN KEY (constituent_id) REFERENCES constituents(constituent_id)
);

-- Create indexes for common queries
CREATE INDEX idx_gifts_constituent ON gifts(constituent_id);
CREATE INDEX idx_gifts_date ON gifts(gift_date);
CREATE INDEX idx_gifts_campaign ON gifts(campaign);
CREATE INDEX idx_engagements_constituent ON engagements(constituent_id);
CREATE INDEX idx_engagements_date ON engagements(engagement_date);
CREATE INDEX idx_prospects_stage ON prospects(stage);
CREATE INDEX idx_constituents_school ON constituents(school);
CREATE INDEX idx_constituents_region ON constituents(region);

-- Create views for common reporting needs

-- View: Active Donors (gifts in last 24 months)
CREATE VIEW vw_active_donors AS
SELECT DISTINCT c.*
FROM constituents c
INNER JOIN gifts g ON c.constituent_id = g.constituent_id
WHERE g.gift_date >= date('now', '-24 months');

-- View: Campaign Performance Summary
CREATE VIEW vw_campaign_performance AS
SELECT 
    campaign,
    COUNT(DISTINCT constituent_id) as donor_count,
    COUNT(gift_id) as gift_count,
    SUM(amount) as total_raised,
    AVG(amount) as avg_gift_size,
    MIN(gift_date) as first_gift_date,
    MAX(gift_date) as last_gift_date
FROM gifts
WHERE campaign IS NOT NULL
GROUP BY campaign;

-- View: Constituent Giving Summary
CREATE VIEW vw_constituent_giving_summary AS
SELECT 
    c.constituent_id,
    c.first_name || ' ' || c.last_name as full_name,
    c.school,
    c.region,
    c.primary_relationship,
    COUNT(g.gift_id) as total_gifts,
    SUM(g.amount) as lifetime_giving,
    AVG(g.amount) as avg_gift_size,
    MAX(g.gift_date) as last_gift_date,
    MIN(g.gift_date) as first_gift_date
FROM constituents c
LEFT JOIN gifts g ON c.constituent_id = g.constituent_id
GROUP BY c.constituent_id;

-- View: Engagement Summary by Constituent
CREATE VIEW vw_engagement_summary AS
SELECT 
    c.constituent_id,
    c.first_name || ' ' || c.last_name as full_name,
    COUNT(e.engagement_id) as total_engagements,
    AVG(e.engagement_score) as avg_engagement_score,
    MAX(e.engagement_date) as last_engagement_date,
    COUNT(CASE WHEN e.engagement_type = 'event' THEN 1 END) as event_count,
    COUNT(CASE WHEN e.engagement_type = 'email' THEN 1 END) as email_count,
    COUNT(CASE WHEN e.engagement_type = 'call' THEN 1 END) as call_count,
    COUNT(CASE WHEN e.engagement_type = 'meeting' THEN 1 END) as meeting_count
FROM constituents c
LEFT JOIN engagements e ON c.constituent_id = e.constituent_id
GROUP BY c.constituent_id;

