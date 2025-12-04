#!/usr/bin/env python3
"""
Mini Advancement CRM Analytics Dashboard
Streamlit web application for visualizing advancement data
"""

import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go
from plotly.graph_objects import Figure
from pathlib import Path
from datetime import datetime, timedelta

# Import chatbot (optional)
try:
    from chatbot import AdvancementChatbot
    CHATBOT_AVAILABLE = True
except ImportError:
    CHATBOT_AVAILABLE = False

# Page configuration
st.set_page_config(
    page_title="Advancement CRM Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Get project paths
PROJECT_ROOT = Path(__file__).parent
DB_PATH = PROJECT_ROOT / 'data' / 'advancement_crm.db'

@st.cache_data
def load_data():
    """Load data from database"""
    if not DB_PATH.exists():
        st.error(f"Database not found at {DB_PATH}. Please run 'python scripts/generate_sample_data.py' first.")
        st.stop()
    
    conn = sqlite3.connect(str(DB_PATH))
    
    # Load main tables
    constituents = pd.read_sql_query("SELECT * FROM constituents", conn)
    gifts = pd.read_sql_query("SELECT * FROM gifts", conn)
    engagements = pd.read_sql_query("SELECT * FROM engagements", conn)
    prospects = pd.read_sql_query("SELECT * FROM prospects", conn)
    
    # Load views
    campaign_performance = pd.read_sql_query("SELECT * FROM vw_campaign_performance", conn)
    giving_summary = pd.read_sql_query("SELECT * FROM vw_constituent_giving_summary", conn)
    engagement_summary = pd.read_sql_query("SELECT * FROM vw_engagement_summary", conn)
    
    conn.close()
    
    # Convert dates
    for df in [gifts, engagements, prospects]:
        if 'gift_date' in df.columns:
            df['gift_date'] = pd.to_datetime(df['gift_date'])
        if 'engagement_date' in df.columns:
            df['engagement_date'] = pd.to_datetime(df['engagement_date'])
        if 'expected_close_date' in df.columns:
            df['expected_close_date'] = pd.to_datetime(df['expected_close_date'])
        if 'last_contact_date' in df.columns:
            df['last_contact_date'] = pd.to_datetime(df['last_contact_date'])
    
    return {
        'constituents': constituents,
        'gifts': gifts,
        'engagements': engagements,
        'prospects': prospects,
        'campaign_performance': campaign_performance,
        'giving_summary': giving_summary,
        'engagement_summary': engagement_summary
    }

def dashboard_1_campaign_performance(data):
    """Dashboard 1: Campaign & Gift Performance"""
    st.header("📊 Campaign & Gift Performance")
    
    gifts = data['gifts']
    campaign_perf = data['campaign_performance']
    
    # Filters
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        fiscal_years = sorted(gifts['fiscal_year'].dropna().unique(), reverse=True)
        selected_fy = st.multiselect("Fiscal Year", fiscal_years, default=fiscal_years[:2] if len(fiscal_years) >= 2 else fiscal_years)
    
    with col2:
        campaigns = ['All'] + sorted(gifts['campaign'].dropna().unique().tolist())
        selected_campaign = st.selectbox("Campaign", campaigns)
    
    with col3:
        schools = ['All'] + sorted(data['constituents']['school'].dropna().unique().tolist())
        selected_school = st.selectbox("School", schools)
    
    with col4:
        date_range = st.date_input("Date Range", 
                                   value=(gifts['gift_date'].min().date(), gifts['gift_date'].max().date()),
                                   min_value=gifts['gift_date'].min().date(),
                                   max_value=gifts['gift_date'].max().date())
    
    # Filter data
    filtered_gifts = gifts.copy()
    if selected_fy:
        filtered_gifts = filtered_gifts[filtered_gifts['fiscal_year'].isin(selected_fy)]
    if selected_campaign != 'All':
        filtered_gifts = filtered_gifts[filtered_gifts['campaign'] == selected_campaign]
    if len(date_range) == 2:
        filtered_gifts = filtered_gifts[
            (filtered_gifts['gift_date'].dt.date >= date_range[0]) &
            (filtered_gifts['gift_date'].dt.date <= date_range[1])
        ]
    
    # Merge with constituents for school filter
    if selected_school != 'All':
        filtered_gifts = filtered_gifts.merge(
            data['constituents'][['constituent_id', 'school']],
            on='constituent_id',
            how='left'
        )
        filtered_gifts = filtered_gifts[filtered_gifts['school'] == selected_school]
    
    # KPI Cards
    st.subheader("Key Metrics")
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    
    total_revenue = filtered_gifts['amount'].sum()
    donor_count = filtered_gifts['constituent_id'].nunique()
    gift_count = len(filtered_gifts)
    avg_gift = filtered_gifts['amount'].mean()
    
    kpi1.metric("Total Revenue", f"${total_revenue:,.0f}")
    kpi2.metric("Donor Count", f"{donor_count:,}")
    kpi3.metric("Gift Count", f"{gift_count:,}")
    kpi4.metric("Avg Gift Size", f"${avg_gift:,.0f}")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue by Campaign
        campaign_revenue = filtered_gifts.groupby('campaign')['amount'].sum().sort_values(ascending=False).head(10)
        fig = px.bar(
            x=campaign_revenue.values,
            y=campaign_revenue.index,
            orientation='h',
            title="Revenue by Campaign",
            labels={'x': 'Revenue ($)', 'y': 'Campaign'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Revenue by School
        if selected_school == 'All':
            school_revenue = filtered_gifts.merge(
                data['constituents'][['constituent_id', 'school']],
                on='constituent_id',
                how='left'
            ).groupby('school')['amount'].sum().sort_values(ascending=False)
            
            fig = px.bar(
                x=school_revenue.values,
                y=school_revenue.index,
                orientation='h',
                title="Revenue by School",
                labels={'x': 'Revenue ($)', 'y': 'School'}
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info(f"Showing data for {selected_school} only")
    
    # Year-over-Year Trend
    st.subheader("Year-over-Year Trend")
    monthly_revenue = filtered_gifts.groupby(
        filtered_gifts['gift_date'].dt.to_period('M')
    )['amount'].sum().reset_index()
    monthly_revenue['gift_date'] = monthly_revenue['gift_date'].astype(str)
    
    fig = px.line(
        monthly_revenue,
        x='gift_date',
        y='amount',
        title="Monthly Revenue Trend",
        labels={'gift_date': 'Month', 'amount': 'Revenue ($)'}
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Campaign Performance Table
    st.subheader("Campaign Performance Summary")
    campaign_summary = filtered_gifts.groupby('campaign').agg({
        'constituent_id': 'nunique',
        'amount': ['sum', 'mean', 'count']
    }).round(2)
    campaign_summary.columns = ['Donors', 'Total Revenue', 'Avg Gift', 'Gift Count']
    campaign_summary = campaign_summary.sort_values('Total Revenue', ascending=False)
    st.dataframe(campaign_summary, use_container_width=True)

def dashboard_2_alumni_engagement(data):
    """Dashboard 2: Alumni Engagement & Giving"""
    st.header("🤝 Alumni Engagement & Giving")
    
    engagements = data['engagements']
    giving_summary = data['giving_summary']
    engagement_summary = data['engagement_summary']
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        regions = ['All'] + sorted(data['constituents']['region'].dropna().unique().tolist())
        selected_region = st.selectbox("Region", regions, key='eng_region')
    
    with col2:
        min_score = st.slider("Min Engagement Score", 1, 5, 3, key='min_score')
    
    with col3:
        date_range_days = st.selectbox("Time Period", 
                                     [90, 180, 365, 730],
                                     index=2,
                                     format_func=lambda x: f"Last {x} days")
    
    # Merge data
    merged = engagement_summary.merge(
        giving_summary[['constituent_id', 'lifetime_giving', 'total_gifts']],
        on='constituent_id',
        how='left'
    ).merge(
        data['constituents'][['constituent_id', 'region', 'school', 'primary_relationship']],
        on='constituent_id',
        how='left'
    )
    
    # Filter
    filtered = merged.copy()
    if selected_region != 'All':
        filtered = filtered[filtered['region'] == selected_region]
    
    filtered = filtered[filtered['avg_engagement_score'] >= min_score]
    filtered = filtered[filtered['primary_relationship'] == 'Alumni']
    
    # KPI Cards
    st.subheader("Key Metrics")
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    
    engaged_count = len(filtered)
    avg_engagement = filtered['avg_engagement_score'].mean()
    high_eng_low_giving = len(filtered[(filtered['avg_engagement_score'] >= 3) & 
                                       ((filtered['lifetime_giving'].isna()) | (filtered['lifetime_giving'] == 0))])
    total_engagements = filtered['total_engagements'].sum()
    
    kpi1.metric("Engaged Alumni", f"{engaged_count:,}")
    kpi2.metric("Avg Engagement Score", f"{avg_engagement:.2f}")
    kpi3.metric("High Eng, Low Giving", f"{high_eng_low_giving:,}")
    kpi4.metric("Total Engagements", f"{total_engagements:,}")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Engagement Score vs Lifetime Giving
        fig = px.scatter(
            filtered.head(500),  # Limit for performance
            x='avg_engagement_score',
            y='lifetime_giving',
            size='total_engagements',
            color='region',
            hover_data=['constituent_id'],
            title="Engagement Score vs Lifetime Giving",
            labels={'avg_engagement_score': 'Avg Engagement Score', 
                   'lifetime_giving': 'Lifetime Giving ($)'}
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Engagement by Type
        engagement_types = engagements['engagement_type'].value_counts()
        fig = px.pie(
            values=engagement_types.values,
            names=engagement_types.index,
            title="Engagement Type Distribution"
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Engaged But Not Giving Table
    st.subheader("Engaged Alumni (Score ≥ 3) with Low/No Giving")
    opportunity_list = filtered[
        (filtered['avg_engagement_score'] >= 3) & 
        ((filtered['lifetime_giving'].isna()) | (filtered['lifetime_giving'] < 1000))
    ][['constituent_id', 'avg_engagement_score', 'total_engagements', 
       'lifetime_giving', 'region', 'school']].sort_values('avg_engagement_score', ascending=False)
    
    st.dataframe(opportunity_list.head(50), use_container_width=True)
    
    if st.button("Export to CSV"):
        csv = opportunity_list.to_csv(index=False)
        st.download_button("Download CSV", csv, "engaged_not_giving.csv", "text/csv")

def dashboard_3_prospect_pipeline(data):
    """Dashboard 3: Prospect Pipeline"""
    st.header("🎯 Prospect Pipeline")
    
    prospects = data['prospects']
    constituents = data['constituents']
    
    # Merge with constituent data
    prospects_merged = prospects.merge(
        constituents[['constituent_id', 'first_name', 'last_name', 'school', 'region']],
        on='constituent_id',
        how='left'
    )
    prospects_merged['full_name'] = prospects_merged['first_name'] + ' ' + prospects_merged['last_name']
    prospects_merged['weighted_value'] = prospects_merged['ask_amount'] * prospects_merged['probability'] / 100
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        stages = ['All'] + sorted(prospects['stage'].unique().tolist())
        selected_stage = st.selectbox("Stage", stages, key='prospect_stage')
    
    with col2:
        officers = ['All'] + sorted(prospects['assigned_officer'].dropna().unique().tolist())
        selected_officer = st.selectbox("Assigned Officer", officers, key='officer')
    
    with col3:
        min_probability = st.slider("Min Probability", 0, 100, 0, key='min_prob')
    
    # Filter
    filtered = prospects_merged.copy()
    if selected_stage != 'All':
        filtered = filtered[filtered['stage'] == selected_stage]
    if selected_officer != 'All':
        filtered = filtered[filtered['assigned_officer'] == selected_officer]
    filtered = filtered[filtered['probability'] >= min_probability]
    
    # KPI Cards
    st.subheader("Pipeline Metrics")
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    
    total_pipeline = filtered['ask_amount'].sum()
    weighted_pipeline = filtered['weighted_value'].sum()
    prospect_count = len(filtered)
    in_solicitation = len(filtered[filtered['stage'] == 'Solicitation'])
    
    kpi1.metric("Total Pipeline Value", f"${total_pipeline:,.0f}")
    kpi2.metric("Weighted Pipeline", f"${weighted_pipeline:,.0f}")
    kpi3.metric("Prospect Count", f"{prospect_count:,}")
    kpi4.metric("In Solicitation", f"{in_solicitation:,}")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Pipeline by Stage (Funnel)
        stage_summary = filtered.groupby('stage').agg({
            'ask_amount': 'sum',
            'weighted_value': 'sum',
            'prospect_id': 'count'
        }).reset_index()
        
        fig = go.Figure(go.Funnel(
            y=stage_summary['stage'],
            x=stage_summary['weighted_value'],
            textposition="inside",
            textinfo="value+percent initial"
        ))
        fig.update_layout(title="Pipeline Value by Stage", height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Expected Revenue by Month
        filtered['close_month'] = pd.to_datetime(filtered['expected_close_date']).dt.to_period('M')
        monthly_pipeline = filtered.groupby('close_month')['weighted_value'].sum().reset_index()
        monthly_pipeline['close_month'] = monthly_pipeline['close_month'].astype(str)
        
        fig = px.bar(
            monthly_pipeline,
            x='close_month',
            y='weighted_value',
            title="Expected Revenue by Month",
            labels={'close_month': 'Month', 'weighted_value': 'Expected Revenue ($)'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Top Prospects Table
    st.subheader("Top Prospects")
    top_prospects = filtered.nlargest(20, 'weighted_value')[
        ['full_name', 'stage', 'ask_amount', 'probability', 'weighted_value', 
         'expected_close_date', 'assigned_officer', 'school']
    ].sort_values('weighted_value', ascending=False)
    
    st.dataframe(top_prospects, use_container_width=True)
    
    # Pipeline by Officer
    st.subheader("Pipeline by Officer")
    officer_pipeline = filtered.groupby('assigned_officer').agg({
        'weighted_value': 'sum',
        'prospect_id': 'count'
    }).sort_values('weighted_value', ascending=False)
    officer_pipeline.columns = ['Pipeline Value', 'Prospect Count']
    st.dataframe(officer_pipeline, use_container_width=True)

def dashboard_chatbot(data):
    """Dashboard 4: AI Chatbot for Questions"""
    st.header("💬 Ask Questions About Your Data")
    
    st.markdown("""
    Ask me anything about:
    - The data in your database
    - The dashboards and what they show
    - Key metrics and how they're calculated
    - Database structure
    - How to use the system
    """)
    
    # Initialize chatbot
    if 'chatbot' not in st.session_state:
        # Try to get API key from environment or user input
        api_key = None
        use_openai = st.checkbox("Use OpenAI API for advanced responses (requires API key)", value=False)
        
        if use_openai:
            api_key_input = st.text_input("Enter OpenAI API Key (or set OPENAI_API_KEY environment variable)", type="password")
            if api_key_input:
                api_key = api_key_input
            elif hasattr(st, 'secrets') and hasattr(st.secrets, 'get'):
                api_key = st.secrets.get("OPENAI_API_KEY")
        
        try:
            st.session_state.chatbot = AdvancementChatbot(api_key=api_key, use_openai=use_openai and api_key is not None)
            st.session_state.chatbot_use_openai = use_openai and api_key is not None
        except Exception as e:
            st.error(f"Error initializing chatbot: {e}")
            st.session_state.chatbot = AdvancementChatbot(use_openai=False)
            st.session_state.chatbot_use_openai = False
    
    # Initialize chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Display chat history
    st.markdown("### Conversation")
    
    chat_container = st.container()
    with chat_container:
        for i, message in enumerate(st.session_state.chat_history):
            if message['role'] == 'user':
                with st.chat_message("user"):
                    st.write(message['content'])
            else:
                with st.chat_message("assistant"):
                    st.write(message['content'])
    
    # Chat input
    user_question = st.chat_input("Ask a question about the data or dashboards...")
    
    if user_question:
        # Add user message to history
        st.session_state.chat_history.append({
            'role': 'user',
            'content': user_question
        })
        
        # Get response
        with st.spinner("Thinking..."):
            try:
                # Convert history format for chatbot
                conversation_history = [
                    {'role': msg['role'], 'content': msg['content']}
                    for msg in st.session_state.chat_history[:-1]  # Exclude current question
                ]
                
                response = st.session_state.chatbot.chat(user_question, conversation_history)
                
                # Add assistant response to history
                st.session_state.chat_history.append({
                    'role': 'assistant',
                    'content': response
                })
                
                # Rerun to show new messages
                st.rerun()
                
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                st.session_state.chat_history.append({
                    'role': 'assistant',
                    'content': error_msg
                })
                st.error(error_msg)
                st.rerun()
    
    # Example questions
    st.markdown("---")
    st.markdown("### Example Questions")
    
    example_questions = [
        "How many donors are in the system?",
        "What does the Campaign Performance dashboard show?",
        "What is an Active Donor?",
        "Show me the top 10 donors by lifetime giving",
        "Explain the database structure",
        "What metrics are available?",
        "How do I use the Alumni Engagement dashboard?",
    ]
    
    cols = st.columns(2)
    for i, question in enumerate(example_questions):
        with cols[i % 2]:
            if st.button(f"💡 {question}", key=f"example_{i}"):
                # Add to chat
                st.session_state.chat_history.append({
                    'role': 'user',
                    'content': question
                })
                
                with st.spinner("Thinking..."):
                    try:
                        conversation_history = [
                            {'role': msg['role'], 'content': msg['content']}
                            for msg in st.session_state.chat_history[:-1]
                        ]
                        response = st.session_state.chatbot.chat(question, conversation_history)
                        st.session_state.chat_history.append({
                            'role': 'assistant',
                            'content': response
                        })
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.chat_history = []
        st.rerun()

def main():
    """Main application"""
    # Sidebar
    st.sidebar.title("🎓 Advancement CRM Analytics")
    st.sidebar.markdown("---")
    
    # Check if database exists
    if not DB_PATH.exists():
        st.sidebar.error("⚠️ Database not found!")
        st.sidebar.info("Please run: `python scripts/generate_sample_data.py`")
        st.stop()
    
    # Load data
    with st.spinner("Loading data..."):
        data = load_data()
    
    st.sidebar.success(f"✅ Database loaded")
    st.sidebar.info(f"""
    **Data Summary:**
    - Constituents: {len(data['constituents']):,}
    - Gifts: {len(data['gifts']):,}
    - Engagements: {len(data['engagements']):,}
    - Prospects: {len(data['prospects']):,}
    """)
    
    # Dashboard selection
    st.sidebar.markdown("---")
    
    # Chatbot option
    if CHATBOT_AVAILABLE:
        show_chatbot = st.sidebar.checkbox("💬 Ask Questions (AI Chatbot)", value=False)
        if show_chatbot:
            dashboard = "Chatbot"
        else:
            dashboard = st.sidebar.radio(
                "Select Dashboard",
                ["Campaign Performance", "Alumni Engagement", "Prospect Pipeline"]
            )
    else:
        show_chatbot = False
        dashboard = st.sidebar.radio(
            "Select Dashboard",
            ["Campaign Performance", "Alumni Engagement", "Prospect Pipeline"]
        )
    
    st.sidebar.markdown("---")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About")
    st.sidebar.info("""
    This is a portfolio project demonstrating
    Advancement Systems & Analytics skills.
    
    Built with:
    - SQLite database
    - Streamlit dashboard
    - Plotly visualizations
    """)
    
    # Render selected dashboard or chatbot
    if dashboard == "Chatbot" and CHATBOT_AVAILABLE:
        dashboard_chatbot(data)
    elif dashboard == "Campaign Performance":
        dashboard_1_campaign_performance(data)
    elif dashboard == "Alumni Engagement":
        dashboard_2_alumni_engagement(data)
    elif dashboard == "Prospect Pipeline":
        dashboard_3_prospect_pipeline(data)

if __name__ == "__main__":
    main()

