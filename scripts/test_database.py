#!/usr/bin/env python3
"""
Comprehensive test script for Mini Advancement CRM
Tests database, data quality, and CSV exports
"""

import sqlite3
import pandas as pd
import os
from pathlib import Path

# Get project root
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent
DB_PATH = PROJECT_ROOT / 'data' / 'advancement_crm.db'
EXPORTS_DIR = PROJECT_ROOT / 'data' / 'exports'

def print_test(name):
    """Print test header"""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print('='*60)

def test_database_connection():
    """Test 1: Database connection and file existence"""
    print_test("Database Connection")
    
    if not DB_PATH.exists():
        print("❌ FAIL: Database file not found!")
        print(f"   Expected: {DB_PATH}")
        print("   Solution: Run 'python scripts/generate_sample_data.py' first")
        return False
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        conn.close()
        print("✅ PASS: Database connection successful")
        print(f"   Database size: {DB_PATH.stat().st_size / 1024:.1f} KB")
        return True
    except Exception as e:
        print(f"❌ FAIL: Database connection failed: {e}")
        return False

def test_tables_exist():
    """Test 2: Verify all tables exist"""
    print_test("Table Existence")
    
    expected_tables = ['constituents', 'gifts', 'engagements', 'prospects']
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        
        # Get all tables
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name NOT LIKE 'sqlite_%'
        """)
        existing_tables = [row[0] for row in cursor.fetchall()]
        
        all_exist = True
        for table in expected_tables:
            if table in existing_tables:
                print(f"✅ PASS: Table '{table}' exists")
            else:
                print(f"❌ FAIL: Table '{table}' not found")
                all_exist = False
        
        conn.close()
        return all_exist
    except Exception as e:
        print(f"❌ FAIL: Error checking tables: {e}")
        return False

def test_views_exist():
    """Test 3: Verify all views exist"""
    print_test("View Existence")
    
    expected_views = [
        'vw_active_donors',
        'vw_campaign_performance',
        'vw_constituent_giving_summary',
        'vw_engagement_summary'
    ]
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        
        # Get all views
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='view'
        """)
        existing_views = [row[0] for row in cursor.fetchall()]
        
        all_exist = True
        for view in expected_views:
            if view in existing_views:
                print(f"✅ PASS: View '{view}' exists")
            else:
                print(f"❌ FAIL: View '{view}' not found")
                all_exist = False
        
        conn.close()
        return all_exist
    except Exception as e:
        print(f"❌ FAIL: Error checking views: {e}")
        return False

def test_data_counts():
    """Test 4: Verify data counts are reasonable"""
    print_test("Data Counts")
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        
        # Expected ranges (with some flexibility)
        expected_ranges = {
            'constituents': (400, 600),
            'gifts': (1000, 1500),
            'engagements': (1500, 2500),
            'prospects': (100, 200)
        }
        
        all_pass = True
        for table, (min_count, max_count) in expected_ranges.items():
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            
            if min_count <= count <= max_count:
                print(f"✅ PASS: {table} has {count} records (expected {min_count}-{max_count})")
            else:
                print(f"⚠️  WARN: {table} has {count} records (expected {min_count}-{max_count})")
                all_pass = False
        
        conn.close()
        return all_pass
    except Exception as e:
        print(f"❌ FAIL: Error checking data counts: {e}")
        return False

def test_data_quality():
    """Test 5: Data quality checks"""
    print_test("Data Quality")
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        
        all_pass = True
        
        # Test 1: No orphaned gifts
        cursor.execute("""
            SELECT COUNT(*) 
            FROM gifts g
            LEFT JOIN constituents c ON g.constituent_id = c.constituent_id
            WHERE c.constituent_id IS NULL
        """)
        orphaned = cursor.fetchone()[0]
        if orphaned == 0:
            print("✅ PASS: No orphaned gifts (all gifts have valid constituents)")
        else:
            print(f"❌ FAIL: Found {orphaned} orphaned gifts")
            all_pass = False
        
        # Test 2: Gift amounts are positive
        cursor.execute("SELECT COUNT(*) FROM gifts WHERE amount <= 0")
        negative = cursor.fetchone()[0]
        if negative == 0:
            print("✅ PASS: All gift amounts are positive")
        else:
            print(f"❌ FAIL: Found {negative} gifts with non-positive amounts")
            all_pass = False
        
        # Test 3: Engagement scores are in valid range
        cursor.execute("SELECT COUNT(*) FROM engagements WHERE engagement_score NOT BETWEEN 1 AND 5")
        invalid_scores = cursor.fetchone()[0]
        if invalid_scores == 0:
            print("✅ PASS: All engagement scores are between 1-5")
        else:
            print(f"❌ FAIL: Found {invalid_scores} engagements with invalid scores")
            all_pass = False
        
        # Test 4: Dates are reasonable
        cursor.execute("SELECT MIN(gift_date), MAX(gift_date) FROM gifts")
        min_date, max_date = cursor.fetchone()
        print(f"✅ PASS: Gift dates range from {min_date} to {max_date}")
        
        # Test 5: Prospect probabilities are valid
        cursor.execute("SELECT COUNT(*) FROM prospects WHERE probability NOT BETWEEN 0 AND 100")
        invalid_prob = cursor.fetchone()[0]
        if invalid_prob == 0:
            print("✅ PASS: All prospect probabilities are between 0-100")
        else:
            print(f"❌ FAIL: Found {invalid_prob} prospects with invalid probabilities")
            all_pass = False
        
        conn.close()
        return all_pass
    except Exception as e:
        print(f"❌ FAIL: Error in data quality checks: {e}")
        return False

def test_sample_queries():
    """Test 6: Sample queries work"""
    print_test("Sample Queries")
    
    try:
        conn = sqlite3.connect(str(DB_PATH))
        cursor = conn.cursor()
        
        # Query 1: Top donors
        cursor.execute("""
            SELECT COUNT(*) 
            FROM (
                SELECT c.constituent_id, SUM(g.amount) as total
                FROM constituents c
                JOIN gifts g ON c.constituent_id = g.constituent_id
                GROUP BY c.constituent_id
                ORDER BY total DESC
                LIMIT 10
            )
        """)
        top_donors = cursor.fetchone()[0]
        print(f"✅ PASS: Top donors query returned {top_donors} results")
        
        # Query 2: Campaign performance
        cursor.execute("SELECT COUNT(*) FROM vw_campaign_performance")
        campaigns = cursor.fetchone()[0]
        print(f"✅ PASS: Campaign performance view returned {campaigns} campaigns")
        
        # Query 3: Active donors
        cursor.execute("SELECT COUNT(*) FROM vw_active_donors")
        active = cursor.fetchone()[0]
        print(f"✅ PASS: Active donors view returned {active} donors")
        
        conn.close()
        return True
    except Exception as e:
        print(f"❌ FAIL: Error in sample queries: {e}")
        return False

def test_csv_exports():
    """Test 7: CSV files exist and are readable"""
    print_test("CSV Exports")
    
    expected_files = [
        'constituents.csv',
        'gifts.csv',
        'engagements.csv',
        'prospects.csv',
        'vw_active_donors.csv',
        'vw_campaign_performance.csv',
        'vw_constituent_giving_summary.csv',
        'vw_engagement_summary.csv'
    ]
    
    if not EXPORTS_DIR.exists():
        print(f"❌ FAIL: Exports directory not found: {EXPORTS_DIR}")
        return False
    
    all_pass = True
    for filename in expected_files:
        filepath = EXPORTS_DIR / filename
        if not filepath.exists():
            print(f"❌ FAIL: CSV file not found: {filename}")
            all_pass = False
            continue
        
        try:
            # Try to read the CSV
            df = pd.read_csv(filepath)
            size_kb = filepath.stat().st_size / 1024
            print(f"✅ PASS: {filename} - {len(df)} rows, {len(df.columns)} cols, {size_kb:.1f} KB")
        except Exception as e:
            print(f"❌ FAIL: Cannot read {filename}: {e}")
            all_pass = False
    
    return all_pass

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("MINI ADVANCEMENT CRM - COMPREHENSIVE TEST SUITE")
    print("="*60)
    
    tests = [
        ("Database Connection", test_database_connection),
        ("Tables Exist", test_tables_exist),
        ("Views Exist", test_views_exist),
        ("Data Counts", test_data_counts),
        ("Data Quality", test_data_quality),
        ("Sample Queries", test_sample_queries),
        ("CSV Exports", test_csv_exports),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ FAIL: Test '{name}' crashed: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your database is ready to use.")
        print("\nNext steps:")
        print("1. Import CSV files into Power BI or Tableau")
        print("2. Build dashboards using docs/report_catalog.md")
        print("3. Review documentation in docs/ folder")
    else:
        print("\n⚠️  Some tests failed. Please review errors above.")
        print("   Try running: python scripts/generate_sample_data.py")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)

