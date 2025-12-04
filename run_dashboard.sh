#!/bin/bash
# Startup script for the Advancement CRM Dashboard

echo "🎓 Mini Advancement CRM Analytics Dashboard"
echo "=============================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Check if database exists
if [ ! -f "data/advancement_crm.db" ]; then
    echo ""
    echo "⚠️  Database not found. Generating sample data..."
    python scripts/generate_sample_data.py
    echo ""
fi

# Start Streamlit app
echo "Starting dashboard..."
echo "Dashboard will open in your browser at http://localhost:8501"
echo ""
streamlit run app.py

