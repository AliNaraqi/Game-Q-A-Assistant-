Game Q&A Assistant - Chatbot Application

I built this LLM-powered chatbot application to help users ask questions about games. The app uses LangChain and OpenAI to provide intelligent responses about video games, board games, card games, and gaming strategies.

Features

The chatbot can answer questions about:
- Video games across all platforms (PC, console, mobile)
- Board games and tabletop games
- Card games and their mechanics
- Game strategies, tips, and tactics
- Game reviews and recommendations
- Gaming history and trivia
- Game development and industry news

The application includes web search capabilities, so it can find current information about latest game releases, reviews, and news.

User Interface

I created a beautiful Streamlit interface with:
- Game-themed background image that covers the entire page
- Glassmorphism effects on chat messages and input field
- White text throughout for visibility on the dark background
- Centered chat input at the bottom (ChatGPT-style)
- Colorful gradient chat bubbles for user and assistant messages
- Transparent glassmorphism boxes that show the background image

Technical Details

The application uses:
- LangChain for agent creation and prompt management
- OpenAI GPT-4o-mini for language model responses
- DuckDuckGo Search for web search functionality
- Streamlit for the web interface
- Python dotenv for environment variable management


The chatbot uses an agent-based architecture with memory. When you ask a question:
- The agent processes your question using the GPT-4o-mini model
- If the question requires current information (mentions "latest", "recent", "new", etc.), it automatically searches the web
- The response is generated and displayed in a glassmorphism chat bubble
- Your conversation history is maintained for context in follow-up questions

The application is standalone and doesn't require the notebook to be running. All agent initialization happens within the Streamlit app itself.

File Structure

- Game_QA_App.ipynb: Main notebook with agent setup and Streamlit app generation
- game_chat_streamlit.py: Standalone Streamlit application
- api.env: Configuration file for API keys
- ChatGPT Image Dec 28, 2025, 11_57_29 AM.png: Background image for the chatbot interface


Enjoy chatting about games!

