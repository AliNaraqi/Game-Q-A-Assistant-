"""
🎮 Game Q&A Chat App - Streamlit Interface
A beautiful, colorful chat interface for asking questions about games
"""

import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from game_qa_functions import invoke_with_memory, chat_history_messages
except ImportError:
    
    st.error("⚠️ Please run the notebook cells first to initialize the agent!")
    st.stop()

st.set_page_config(
    page_title="🎮 Game Q&A Assistant",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>
    /* Colorful gradient background */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #4facfe 75%, #00f2fe 100%);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Chat container with glassmorphism effect */
    .chat-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin: 10px 0;
    }
    
    /* User message styling */
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 20px 20px 5px 20px;
        margin: 10px 0;
        margin-left: 20%;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    /* AI message styling */
    .ai-message {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 20px 20px 20px 5px;
        margin: 10px 0;
        margin-right: 20%;
        box-shadow: 0 4px 15px rgba(240, 147, 251, 0.4);
    }
    
    /* Main title */
    h1 {
        color: white;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        text-align: center;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
</style>
""", unsafe_allow_html=True)
if "messages" not in st.session_state:
    st.session_state.messages = []


st.title("🎮 Game Q&A Assistant")
st.markdown("""
<div style='text-align: center; color: white; margin-bottom: 30px;'>
    <h3>Ask me anything about games! 🎯🎲🃏</h3>
    <p>Video games • Board games • Card games • Strategies • Reviews</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("💡 Example Questions")
    example_questions = [
        "What are the best RPG games for beginners?",
        "Explain how deck-building works in card games",
        "What's the difference between RTS and turn-based strategy games?",
        "Recommend some cooperative board games",
        "What are the latest game releases this year?",
        "How do I get better at chess?",
        "What makes a good game design?",
        "Compare Minecraft and Terraria"
    ]
    
    for example in example_questions:
        if st.button(f"💬 {example}", key=f"example_{example[:20]}"):
            st.session_state.user_input = example
    
    st.markdown("---")
    st.markdown("### 🎨 Features")
    st.markdown("""
    - 🎯 Video games (all platforms)
    - 🎲 Board games
    - 🃏 Card games
    - 💡 Strategies & tips
    - 📰 Latest news
    - 🎨 Game development
    """)
    
    if st.button("🗑️ Clear Chat History", type="secondary"):
        st.session_state.messages = []
        chat_history_messages.clear()
        st.rerun()

# Display chat messages
chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="user-message">
                <strong>You:</strong> {message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="ai-message">
                <strong>🎮 Assistant:</strong> {message["content"]}
            </div>
            """, unsafe_allow_html=True)


user_input = st.chat_input("Type your question about games here...")


if user_input or "user_input" in st.session_state:
    
    question = user_input if user_input else st.session_state.get("user_input", "")
    if "user_input" in st.session_state:
        del st.session_state.user_input
    
    if question:
        
        st.session_state.messages.append({"role": "user", "content": question})
        
       
        with chat_container:
            st.markdown(f"""
            <div class="user-message">
                <strong>You:</strong> {question}
            </div>
            """, unsafe_allow_html=True)
        
     
        with st.spinner("🎮 Thinking..."):
            try:
                response = invoke_with_memory(question)
                answer = response.get("output", "Sorry, I couldn't generate a response.")
            except Exception as e:
                answer = f"❌ Error: {str(e)}"
        
    
        st.session_state.messages.append({"role": "assistant", "content": answer})
        
     
        with chat_container:
            st.markdown(f"""
            <div class="ai-message">
                <strong>🎮 Assistant:</strong> {answer}
            </div>
            """, unsafe_allow_html=True)
        
       
        st.rerun()


st.markdown("""
<div style='text-align: center; color: white; margin-top: 30px; padding: 20px;'>
    <p>💡 <strong>Tip:</strong> This assistant uses AI and may search the web for current information</p>
</div>
""", unsafe_allow_html=True)

