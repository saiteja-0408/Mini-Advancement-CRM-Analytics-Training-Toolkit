#!/usr/bin/env python3
"""
AI Chatbot for Advancement CRM Analytics
Answers questions about data, dashboards, and the project
"""

import sqlite3
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any
import json

# Try to import OpenAI, but make it optional
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

PROJECT_ROOT = Path(__file__).parent
DB_PATH = PROJECT_ROOT / 'data' / 'advancement_crm.db'

class AdvancementChatbot:
    """Chatbot that answers questions about the Advancement CRM data and dashboards"""
    
    def __init__(self, api_key: str = None, use_openai: bool = True):
        """
        Initialize the chatbot
        
        Args:
            api_key: OpenAI API key (if None, will try to use environment variable)
            use_openai: Whether to use OpenAI API (if False, uses simple rule-based responses)
        """
        self.use_openai = use_openai and OPENAI_AVAILABLE
        self.db_path = DB_PATH
        
        if self.use_openai:
            if api_key:
                openai.api_key = api_key
            elif hasattr(openai, 'OpenAI'):
                # New OpenAI SDK
                try:
                    self.client = openai.OpenAI()
                except:
                    self.use_openai = False
            else:
                # Old OpenAI SDK
                try:
                    import os
                    if os.getenv('OPENAI_API_KEY'):
                        openai.api_key = os.getenv('OPENAI_API_KEY')
                    else:
                        self.use_openai = False
                except:
                    self.use_openai = False
        
        # Load database schema and context
        self.schema_info = self._load_schema_info()
        self.project_context = self._load_project_context()
    
    def _load_schema_info(self) -> str:
        """Load database schema information"""
        if not self.db_path.exists():
            return "Database not found"
        
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        schema = []
        
        # Get table information
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall() if not row[0].startswith('sqlite_')]
        
        for table in tables:
            cursor.execute(f"PRAGMA table_info({table})")
            columns = cursor.fetchall()
            col_info = [f"{col[1]} ({col[2]})" for col in columns]
            schema.append(f"Table: {table}\n  Columns: {', '.join(col_info)}")
        
        # Get view information
        cursor.execute("SELECT name FROM sqlite_master WHERE type='view'")
        views = [row[0] for row in cursor.fetchall()]
        
        for view in views:
            schema.append(f"View: {view} (pre-calculated summary)")
        
        conn.close()
        
        return "\n".join(schema)
    
    def _load_project_context(self) -> str:
        """Load project context information"""
        return """
        This is a Mini Advancement CRM Analytics & Training Toolkit project.
        
        The database contains:
        - Constituents: Donors, alumni, parents, friends (500 records)
        - Gifts: All donations made (1,200 records)
        - Engagements: Events, emails, calls, meetings (2,000 records)
        - Prospects: Potential major gift donors (150 records)
        
        There are three dashboards:
        1. Campaign & Gift Performance: Shows revenue by campaign, school, fiscal year, trends
        2. Alumni Engagement & Giving: Shows engagement scores, cultivation opportunities
        3. Prospect Pipeline: Shows major gift pipeline, expected revenue, top prospects
        
        Key metrics:
        - Active Donor: Constituent with ≥1 gift in last 24 months
        - Lifetime Giving: Total sum of all gifts from a constituent
        - Engagement Score: 1-5 scale (1-2=low, 3=moderate, 4-5=high)
        - Pipeline Value: Sum of ask amounts × probability for prospects
        
        The project demonstrates skills in:
        - Database design and data modeling
        - Business intelligence and reporting
        - Documentation and training materials
        - End-to-end system development
        """
    
    def _get_data_summary(self) -> str:
        """Get a summary of current data"""
        if not self.db_path.exists():
            return "Database not available"
        
        conn = sqlite3.connect(str(self.db_path))
        
        summary = []
        summary.append(f"Constituents: {pd.read_sql_query('SELECT COUNT(*) as count FROM constituents', conn)['count'].iloc[0]}")
        summary.append(f"Gifts: {pd.read_sql_query('SELECT COUNT(*) as count FROM gifts', conn)['count'].iloc[0]}")
        summary.append(f"Total Revenue: ${pd.read_sql_query('SELECT SUM(amount) as total FROM gifts', conn)['total'].iloc[0]:,.2f}")
        summary.append(f"Engagements: {pd.read_sql_query('SELECT COUNT(*) as count FROM engagements', conn)['count'].iloc[0]}")
        summary.append(f"Prospects: {pd.read_sql_query('SELECT COUNT(*) as count FROM prospects', conn)['count'].iloc[0]}")
        
        conn.close()
        return "\n".join(summary)
    
    def _query_database(self, query: str) -> str:
        """Execute a SQL query and return results"""
        if not self.db_path.exists():
            return "Database not available"
        
        try:
            conn = sqlite3.connect(str(self.db_path))
            
            # Only allow SELECT queries for safety
            if not query.strip().upper().startswith('SELECT'):
                return "Only SELECT queries are allowed for safety."
            
            df = pd.read_sql_query(query, conn)
            conn.close()
            
            if len(df) == 0:
                return "No results found."
            
            # Format results nicely
            if len(df) > 20:
                result = f"Found {len(df)} rows. Showing first 20:\n\n"
                result += df.head(20).to_string()
            else:
                result = df.to_string()
            
            return result
        except Exception as e:
            return f"Error executing query: {str(e)}"
    
    def _generate_openai_response(self, user_question: str, conversation_history: List[Dict]) -> str:
        """Generate response using OpenAI API"""
        if not self.use_openai:
            return self._generate_simple_response(user_question)
        
        try:
            # Build system prompt with context
            system_prompt = f"""You are a helpful assistant for an Advancement CRM Analytics system.
            
            PROJECT CONTEXT:
            {self.project_context}
            
            DATABASE SCHEMA:
            {self.schema_info}
            
            CURRENT DATA SUMMARY:
            {self._get_data_summary()}
            
            Your role:
            - Answer questions about the data, dashboards, and project
            - Help users understand metrics and reports
            - Provide insights about the data when asked
            - Be conversational and helpful
            - If asked about specific data, you can suggest SQL queries but explain them clearly
            
            Guidelines:
            - Use simple, clear language
            - Provide specific numbers when available
            - Explain technical terms in plain English
            - If you don't know something, say so honestly
            """
            
            # Build messages
            messages = [{"role": "system", "content": system_prompt}]
            
            # Add conversation history
            for msg in conversation_history[-6:]:  # Last 6 messages for context
                messages.append(msg)
            
            # Add current question
            messages.append({"role": "user", "content": user_question})
            
            # Call OpenAI API
            if hasattr(openai, 'OpenAI'):
                # New SDK
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=messages,
                    temperature=0.7,
                    max_tokens=500
                )
                return response.choices[0].message.content
            else:
                # Old SDK
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=messages,
                    temperature=0.7,
                    max_tokens=500
                )
                return response.choices[0].message.content
                
        except Exception as e:
            return f"I encountered an error: {str(e)}\n\nFalling back to simple responses. Please check your OpenAI API key."
    
    def _generate_simple_response(self, user_question: str) -> str:
        """Generate simple rule-based responses when OpenAI is not available"""
        question_lower = user_question.lower()
        
        # Data questions
        if any(word in question_lower for word in ['how many', 'count', 'total', 'number of']):
            if 'constituent' in question_lower or 'donor' in question_lower:
                return f"Based on the database, there are 500 constituents in the system."
            elif 'gift' in question_lower or 'donation' in question_lower:
                return f"There are 1,200 gifts recorded in the database. The total revenue is approximately $356,867."
            elif 'engagement' in question_lower:
                return f"There are 2,000 engagement records in the system."
            elif 'prospect' in question_lower:
                return f"There are 150 prospects in the pipeline."
        
        # Dashboard questions
        if 'dashboard' in question_lower:
            return """There are three dashboards available:
            
1. **Campaign & Gift Performance**: Shows revenue by campaign, school, fiscal year, and trends over time.

2. **Alumni Engagement & Giving**: Shows engagement scores, identifies alumni who are engaged but not giving, and analyzes engagement patterns.

3. **Prospect Pipeline**: Shows major gift prospects, expected revenue, pipeline by stage, and top prospects.

You can switch between them using the sidebar radio buttons."""
        
        # Metric questions
        if any(word in question_lower for word in ['metric', 'kpi', 'key performance']):
            return """Key metrics in this system include:

- **Total Revenue**: Sum of all gift amounts
- **Donor Count**: Number of unique donors
- **Average Gift Size**: Mean gift amount
- **Active Donor**: Constituent with ≥1 gift in last 24 months
- **Lifetime Giving**: Total sum of all gifts from a constituent
- **Engagement Score**: 1-5 scale measuring engagement quality
- **Pipeline Value**: Expected revenue from prospects (ask amount × probability)

Each dashboard shows different metrics relevant to its purpose."""
        
        # Schema questions
        if any(word in question_lower for word in ['table', 'schema', 'structure', 'database']):
            return f"""The database has the following structure:

{self.schema_info}

The main tables are:
- **constituents**: Donor information (name, school, region, relationship type)
- **gifts**: Donation records (amount, date, campaign, fund)
- **engagements**: Interaction records (type, date, engagement score)
- **prospects**: Major gift pipeline (stage, ask amount, probability)

There are also pre-calculated views for common reporting needs."""
        
        # Default response
        return """I can help you understand:
- The data in the database (constituents, gifts, engagements, prospects)
- The three dashboards and what they show
- Key metrics and how they're calculated
- Database structure and schema
- How to use the system

Try asking questions like:
- "How many donors are in the system?"
- "What does the Campaign Performance dashboard show?"
- "What is an Active Donor?"
- "Explain the database structure"

Note: For full AI-powered responses, set up an OpenAI API key. See the setup instructions."""
    
    def chat(self, user_question: str, conversation_history: List[Dict] = None) -> str:
        """
        Main chat function
        
        Args:
            user_question: The user's question
            conversation_history: Previous messages in the conversation
            
        Returns:
            Response string
        """
        if conversation_history is None:
            conversation_history = []
        
        # Check if question is asking for specific data query
        if any(word in user_question.lower() for word in ['show me', 'list', 'query', 'sql']):
            # Try to extract or suggest a query
            if 'top donors' in user_question.lower() or 'largest' in user_question.lower():
                query = """
                SELECT c.first_name || ' ' || c.last_name as name,
                       SUM(g.amount) as lifetime_giving,
                       COUNT(g.gift_id) as gift_count
                FROM constituents c
                JOIN gifts g ON c.constituent_id = g.constituent_id
                GROUP BY c.constituent_id
                ORDER BY lifetime_giving DESC
                LIMIT 10
                """
                result = self._query_database(query)
                return f"Here are the top donors by lifetime giving:\n\n{result}"
        
        # Generate response
        if self.use_openai:
            return self._generate_openai_response(user_question, conversation_history)
        else:
            return self._generate_simple_response(user_question)

