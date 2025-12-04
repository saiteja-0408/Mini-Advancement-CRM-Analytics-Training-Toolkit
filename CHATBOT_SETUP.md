# AI Chatbot Setup Guide

The project includes an AI-powered chatbot that can answer questions about your data, dashboards, and the project itself.

---

## Features

The chatbot can:
- ✅ Answer questions about the data (how many donors, total revenue, etc.)
- ✅ Explain what each dashboard shows
- ✅ Define metrics and key terms
- ✅ Describe the database structure
- ✅ Provide insights about the data
- ✅ Answer follow-up questions in conversation

---

## Two Modes

### 1. Simple Mode (No Setup Required)

**Works immediately** with rule-based responses:
- Answers common questions
- Provides basic information
- No API key needed
- Limited to predefined responses

**How to Use:**
- Just enable the chatbot in the sidebar
- Ask questions
- Get instant responses

### 2. AI-Powered Mode (Requires Setup)

**Advanced AI responses** using OpenAI:
- Understands natural language
- Provides detailed, contextual answers
- Can answer complex questions
- Learns from conversation context
- Requires OpenAI API key

---

## Setup Instructions

### Option 1: Using OpenAI API (Recommended for Best Experience)

#### Step 1: Get an OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `sk-...`)

**Note:** OpenAI charges based on usage. For this project, costs are minimal (typically < $1 for many conversations).

#### Step 2: Set Up the API Key

**Method A: Environment Variable (Recommended)**
```bash
# Mac/Linux
export OPENAI_API_KEY="your-api-key-here"

# Windows
set OPENAI_API_KEY=your-api-key-here
```

**Method B: In the Dashboard**
- Enable the chatbot
- Check "Use OpenAI API"
- Enter your API key in the text field
- The key is only stored in your session (not saved)

**Method C: Streamlit Secrets (For Deployment)**
Create `.streamlit/secrets.toml`:
```toml
OPENAI_API_KEY = "your-api-key-here"
```

#### Step 3: Install OpenAI Package

```bash
pip install openai
```

#### Step 4: Use the Chatbot

1. Run the dashboard: `streamlit run app.py`
2. Check "💬 Ask Questions (AI Chatbot)" in the sidebar
3. Start asking questions!

---

### Option 2: Using Local LLM (Advanced)

If you want to use a local language model instead of OpenAI:

#### Using Ollama (Free, Local)

1. Install Ollama: https://ollama.ai/
2. Download a model: `ollama pull llama2`
3. Modify `chatbot.py` to use Ollama API instead of OpenAI

#### Using Other Providers

The chatbot can be modified to work with:
- Anthropic Claude
- Google Gemini
- Azure OpenAI
- Hugging Face models

---

## Example Questions

Try asking:

**About Data:**
- "How many donors are in the system?"
- "What's the total revenue?"
- "Show me the top 10 donors"
- "How many prospects are in the pipeline?"

**About Dashboards:**
- "What does the Campaign Performance dashboard show?"
- "How do I use the Alumni Engagement dashboard?"
- "What metrics are in the Prospect Pipeline dashboard?"

**About Metrics:**
- "What is an Active Donor?"
- "How is Lifetime Giving calculated?"
- "What does Engagement Score mean?"
- "Explain Pipeline Value"

**About Structure:**
- "What tables are in the database?"
- "Explain the database schema"
- "What's the difference between constituents and prospects?"

**Complex Questions:**
- "Which campaigns are performing best?"
- "Who are the most engaged alumni who haven't given?"
- "What's the expected revenue from prospects?"

---

## How It Works

### Architecture

```
User Question
    ↓
Chatbot (chatbot.py)
    ↓
Context Loading:
  - Database Schema
  - Project Information
  - Current Data Summary
    ↓
AI Processing (OpenAI or Simple)
    ↓
Response Generation
    ↓
User Sees Answer
```

### Context Awareness

The chatbot has access to:
1. **Database Schema**: Knows all tables, columns, and views
2. **Project Context**: Understands what the project is about
3. **Data Summary**: Current counts and totals
4. **Conversation History**: Remembers previous questions

### Safety Features

- Only allows SELECT queries (read-only)
- Validates SQL queries before execution
- Handles errors gracefully
- Falls back to simple mode if API fails

---

## Troubleshooting

### "OpenAI API key not found"

**Solution:**
- Make sure you've set the API key (environment variable or in the dashboard)
- Check that the key starts with `sk-`
- Verify the key is valid at https://platform.openai.com/

### "Module 'openai' not found"

**Solution:**
```bash
pip install openai
```

### Chatbot not appearing in sidebar

**Solution:**
- Make sure `chatbot.py` is in the project root
- Check that there are no import errors
- Restart the Streamlit app

### Responses are too simple

**Solution:**
- Enable OpenAI API mode
- Make sure your API key is set
- Check that `openai` package is installed

### API rate limits or errors

**Solution:**
- Check your OpenAI account usage
- Verify you have credits available
- Try again later (rate limits reset)
- Use simple mode as fallback

---

## Customization

### Adding Custom Responses

Edit `chatbot.py` and modify the `_generate_simple_response()` method to add more rule-based responses.

### Changing AI Model

In `chatbot.py`, change the model name:
```python
model="gpt-3.5-turbo"  # Change to gpt-4, gpt-4-turbo, etc.
```

### Adding More Context

Modify `_load_project_context()` to include more information about your specific use case.

---

## Privacy & Security

### Data Privacy
- The chatbot only reads from the database (SELECT queries only)
- No data is written or modified
- API keys are not stored permanently (only in session)

### API Usage
- OpenAI API calls include your question and context
- Review OpenAI's privacy policy: https://openai.com/privacy/
- For sensitive data, use simple mode or local LLM

### Best Practices
- Don't commit API keys to version control
- Use environment variables for API keys
- Review API usage regularly
- Use simple mode for sensitive environments

---

## Cost Estimation

**OpenAI GPT-3.5-turbo:**
- ~$0.001-0.002 per conversation
- Very affordable for personal use
- Free tier available for testing

**Example:**
- 100 conversations ≈ $0.10-0.20
- 1,000 conversations ≈ $1-2

---

## Next Steps

1. ✅ Try simple mode first (no setup needed)
2. ✅ Get OpenAI API key if you want AI-powered responses
3. ✅ Install OpenAI package: `pip install openai`
4. ✅ Set API key and start chatting!
5. ✅ Ask questions and explore the data

---

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review error messages in the dashboard
3. Try simple mode first to verify basic functionality
4. Check that all dependencies are installed

---

**Enjoy your AI-powered data assistant!** 🤖💬

