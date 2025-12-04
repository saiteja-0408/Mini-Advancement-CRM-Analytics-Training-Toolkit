# AI Chatbot Feature - Quick Overview

## What Is It?

An **AI-powered chatbot** integrated into your dashboard that can answer questions about:
- Your data (donors, gifts, engagements, prospects)
- The dashboards and what they show
- Key metrics and how they're calculated
- Database structure
- How to use the system

---

## How It Works

### Two Modes Available

#### 1. **Simple Mode** (Works Immediately)
- ✅ No setup required
- ✅ Instant responses
- ✅ Answers common questions
- ✅ Rule-based (predefined responses)
- ✅ Perfect for basic questions

**Just enable it in the sidebar and start asking!**

#### 2. **AI-Powered Mode** (Advanced)
- 🤖 Uses OpenAI GPT-3.5/GPT-4
- 🧠 Understands natural language
- 💬 Conversational responses
- 📊 Can answer complex questions
- 🔄 Remembers conversation context
- ⚙️ Requires OpenAI API key (see setup guide)

---

## How To Use

### Step 1: Enable the Chatbot
1. Run your dashboard: `streamlit run app.py`
2. In the sidebar, check "💬 Ask Questions (AI Chatbot)"
3. The chatbot interface appears

### Step 2: Ask Questions
Type your question in the chat input at the bottom, or click one of the example questions.

### Step 3: Get Answers
The chatbot responds with:
- Specific numbers from your data
- Explanations of dashboards and metrics
- Helpful context and insights

---

## Example Questions

### About Data
- "How many donors are in the system?"
- "What's the total revenue?"
- "Show me the top 10 donors"
- "How many prospects are in the pipeline?"

### About Dashboards
- "What does the Campaign Performance dashboard show?"
- "How do I use the Alumni Engagement dashboard?"
- "What metrics are in the Prospect Pipeline?"

### About Metrics
- "What is an Active Donor?"
- "How is Lifetime Giving calculated?"
- "What does Engagement Score mean?"

### Complex Questions (AI Mode)
- "Which campaigns are performing best?"
- "Who are the most engaged alumni who haven't given?"
- "What's the expected revenue from prospects?"

---

## Features

✅ **Context-Aware**: Knows your database schema and current data  
✅ **Conversational**: Remembers previous questions in the conversation  
✅ **Safe**: Only reads data (SELECT queries only, no modifications)  
✅ **Smart Fallback**: Falls back to simple mode if API fails  
✅ **Example Questions**: Quick buttons for common questions  
✅ **Clear History**: Button to clear conversation history  

---

## Setup for AI Mode

See `CHATBOT_SETUP.md` for detailed instructions, but quick steps:

1. Get OpenAI API key from https://platform.openai.com/
2. Install: `pip install openai`
3. Set key: `export OPENAI_API_KEY="your-key"`
4. Enable "Use OpenAI API" in chatbot interface
5. Start chatting!

**Cost:** Very affordable (~$0.001-0.002 per conversation)

---

## Technical Details

### Architecture
- **chatbot.py**: Main chatbot class with logic
- **Integrated in app.py**: Added as 4th dashboard option
- **Context Loading**: Automatically loads schema and project info
- **Database Access**: Can query database for specific data

### Safety
- Only SELECT queries allowed (read-only)
- API keys not stored permanently
- Error handling and fallbacks
- No data modification possible

---

## Benefits

### For Users
- Get instant answers without navigating dashboards
- Understand metrics and terminology
- Learn how to use the system
- Explore data through conversation

### For Interviews
- Demonstrates AI/ML integration skills
- Shows understanding of RAG (Retrieval Augmented Generation)
- Highlights ability to build complete, intelligent systems
- Impressive feature to showcase

---

## Next Steps

1. ✅ Try simple mode (works immediately)
2. ✅ Ask some example questions
3. ✅ Set up AI mode for advanced features (optional)
4. ✅ Explore the conversation capabilities

---

**The chatbot makes your project even more impressive and useful!** 🤖✨

