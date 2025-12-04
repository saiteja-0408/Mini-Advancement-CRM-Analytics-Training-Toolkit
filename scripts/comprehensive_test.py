#!/usr/bin/env python3
"""
Comprehensive functionality test for all project components
"""

import sys
from pathlib import Path
import sqlite3
import pandas as pd

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# Import dashboard functions
from app import load_data, dashboard_1_campaign_performance, dashboard_2_alumni_engagement, dashboard_3_prospect_pipeline
import streamlit as st

def test_database_queries():
    """Test all database queries used in the app"""
    print("\n" + "="*60)
    print("TEST: Database Queries")
    print("="*60)
    
    db_path = PROJECT_ROOT / 'data' / 'advancement_crm.db'
    if not db_path.exists():
        print("❌ Database not found")
        return False
    
    conn = sqlite3.connect(str(db_path))
    all_pass = True
    
    queries = {
        'constituents': "SELECT * FROM constituents LIMIT 1",
        'gifts': "SELECT * FROM gifts LIMIT 1",
        'engagements': "SELECT * FROM engagements LIMIT 1",
        'prospects': "SELECT * FROM prospects LIMIT 1",
        'vw_campaign_performance': "SELECT * FROM vw_campaign_performance",
        'vw_constituent_giving_summary': "SELECT * FROM vw_constituent_giving_summary LIMIT 1",
        'vw_engagement_summary': "SELECT * FROM vw_engagement_summary LIMIT 1",
        'vw_active_donors': "SELECT * FROM vw_active_donors LIMIT 1",
    }
    
    for name, query in queries.items():
        try:
            df = pd.read_sql_query(query, conn)
            print(f"✅ {name}: {len(df)} rows returned")
        except Exception as e:
            print(f"❌ {name}: {e}")
            all_pass = False
    
    conn.close()
    return all_pass

def test_data_loading():
    """Test the load_data function"""
    print("\n" + "="*60)
    print("TEST: Data Loading Function")
    print("="*60)
    
    try:
        data = load_data()
        
        required_keys = ['constituents', 'gifts', 'engagements', 'prospects', 
                        'campaign_performance', 'giving_summary', 'engagement_summary']
        
        all_pass = True
        for key in required_keys:
            if key in data:
                df = data[key]
                print(f"✅ {key}: {len(df)} rows, {len(df.columns)} columns")
                
                # Check for empty dataframes
                if len(df) == 0:
                    print(f"⚠️  WARNING: {key} is empty")
            else:
                print(f"❌ {key}: Missing from data dictionary")
                all_pass = False
        
        return all_pass
    except Exception as e:
        print(f"❌ Data loading failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_dashboard_functions():
    """Test that dashboard functions can be called without errors"""
    print("\n" + "="*60)
    print("TEST: Dashboard Functions")
    print("="*60)
    
    try:
        # Load data first
        data = load_data()
        
        # Mock streamlit to avoid needing to run the full app
        class MockStreamlit:
            def header(self, text): pass
            def subheader(self, text): pass
            def metric(self, label, value): pass
            def plotly_chart(self, fig, **kwargs): pass
            def dataframe(self, df, **kwargs): pass
            def columns(self, n): return [MockStreamlit() for _ in range(n)]
            def multiselect(self, *args, **kwargs): return []
            def selectbox(self, *args, **kwargs): return 'All'
            def slider(self, *args, **kwargs): return 3
            def date_input(self, *args, **kwargs): return (None, None)
            def button(self, *args, **kwargs): return False
            def info(self, text): pass
            def error(self, text): pass
            def success(self, text): pass
            def spinner(self, text): 
                class Spinner:
                    def __enter__(self): return self
                    def __exit__(self, *args): pass
                return Spinner()
        
        # Replace streamlit with mock
        import app
        original_st = app.st
        app.st = MockStreamlit()
        
        all_pass = True
        
        # Test Dashboard 1
        try:
            dashboard_1_campaign_performance(data)
            print("✅ Dashboard 1 (Campaign Performance): Function executes without errors")
        except Exception as e:
            print(f"❌ Dashboard 1 failed: {e}")
            all_pass = False
        
        # Test Dashboard 2
        try:
            dashboard_2_alumni_engagement(data)
            print("✅ Dashboard 2 (Alumni Engagement): Function executes without errors")
        except Exception as e:
            print(f"❌ Dashboard 2 failed: {e}")
            all_pass = False
        
        # Test Dashboard 3
        try:
            dashboard_3_prospect_pipeline(data)
            print("✅ Dashboard 3 (Prospect Pipeline): Function executes without errors")
        except Exception as e:
            print(f"❌ Dashboard 3 failed: {e}")
            import traceback
            traceback.print_exc()
            all_pass = False
        
        # Restore original streamlit
        app.st = original_st
        
        return all_pass
    except Exception as e:
        print(f"❌ Dashboard function test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_data_quality():
    """Test data quality and relationships"""
    print("\n" + "="*60)
    print("TEST: Data Quality & Relationships")
    print("="*60)
    
    try:
        data = load_data()
        all_pass = True
        
        # Test 1: Check date columns are datetime
        gifts = data['gifts']
        if 'gift_date' in gifts.columns:
            if pd.api.types.is_datetime64_any_dtype(gifts['gift_date']):
                print("✅ Gift dates are datetime type")
            else:
                print("❌ Gift dates are not datetime type")
                all_pass = False
        
        # Test 2: Check foreign key relationships
        gifts = data['gifts']
        constituents = data['constituents']
        orphaned = gifts[~gifts['constituent_id'].isin(constituents['constituent_id'])]
        if len(orphaned) == 0:
            print("✅ No orphaned gifts (all constituent_ids valid)")
        else:
            print(f"❌ Found {len(orphaned)} orphaned gifts")
            all_pass = False
        
        # Test 3: Check numeric columns
        if gifts['amount'].dtype in ['float64', 'int64']:
            print("✅ Gift amounts are numeric")
        else:
            print("❌ Gift amounts are not numeric")
            all_pass = False
        
        # Test 4: Check engagement scores are in valid range
        engagements = data['engagements']
        if 'engagement_score' in engagements.columns:
            invalid_scores = engagements[
                (engagements['engagement_score'] < 1) | 
                (engagements['engagement_score'] > 5)
            ]
            if len(invalid_scores) == 0:
                print("✅ All engagement scores are in valid range (1-5)")
            else:
                print(f"❌ Found {len(invalid_scores)} invalid engagement scores")
                all_pass = False
        
        return all_pass
    except Exception as e:
        print(f"❌ Data quality test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_csv_exports():
    """Test CSV export files"""
    print("\n" + "="*60)
    print("TEST: CSV Export Files")
    print("="*60)
    
    exports_dir = PROJECT_ROOT / 'data' / 'exports'
    required_files = [
        'constituents.csv',
        'gifts.csv',
        'engagements.csv',
        'prospects.csv',
        'vw_active_donors.csv',
        'vw_campaign_performance.csv',
        'vw_constituent_giving_summary.csv',
        'vw_engagement_summary.csv'
    ]
    
    all_pass = True
    for filename in required_files:
        filepath = exports_dir / filename
        if filepath.exists():
            try:
                df = pd.read_csv(filepath)
                print(f"✅ {filename}: {len(df)} rows, readable")
            except Exception as e:
                print(f"❌ {filename}: Cannot read - {e}")
                all_pass = False
        else:
            print(f"❌ {filename}: File not found")
            all_pass = False
    
    return all_pass

def test_documentation_files():
    """Test that all documentation files exist"""
    print("\n" + "="*60)
    print("TEST: Documentation Files")
    print("="*60)
    
    required_files = [
        'README.md',
        'PROJECT_SUMMARY.md',
        'RESUME_BULLET.md',
        'DASHBOARD_GUIDE.md',
        'TESTING_GUIDE.md',
        'END_TO_END_GUIDE.md',
        'docs/data_dictionary.md',
        'docs/report_catalog.md',
        'docs/process_flow.md',
        'docs/quick_start_guide.md'
    ]
    
    all_pass = True
    for filepath in required_files:
        full_path = PROJECT_ROOT / filepath
        if full_path.exists():
            size = full_path.stat().st_size
            print(f"✅ {filepath}: {size} bytes")
        else:
            print(f"❌ {filepath}: Not found")
            all_pass = False
    
    return all_pass

def main():
    """Run all comprehensive tests"""
    print("\n" + "="*60)
    print("COMPREHENSIVE FUNCTIONALITY TEST")
    print("="*60)
    
    tests = [
        ("Database Queries", test_database_queries),
        ("Data Loading", test_data_loading),
        ("Data Quality", test_data_quality),
        ("Dashboard Functions", test_dashboard_functions),
        ("CSV Exports", test_csv_exports),
        ("Documentation Files", test_documentation_files),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ Test '{name}' crashed: {e}")
            import traceback
            traceback.print_exc()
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
    
    print(f"\nTotal: {passed}/{total} test suites passed")
    
    if passed == total:
        print("\n🎉 All functionality tests passed!")
        return True
    else:
        print("\n⚠️  Some tests failed. Please review errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

