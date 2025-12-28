"""
🎮 Game Q&A Chat App - Beautiful Streamlit Interface with Game-Themed Background
Standalone version that imports from the notebook setup
"""

import streamlit as st
import sys
import os
import base64
import html


current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# Page configuration
st.set_page_config(
    page_title="🎮 Game Q&A Assistant",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

bg_image_path = os.path.join(current_dir, "ChatGPT Image Dec 28, 2025, 11_57_29 AM.png")
bg_image_base64 = ""
if os.path.exists(bg_image_path):
    bg_image_base64 = get_base64_image(bg_image_path)
else:
 
    alt_path = "/Users/apple/Downloads/My Files/My File/Data_Agentic/ChatGPT Image Dec 28, 2025, 11_57_29 AM.png"
    if os.path.exists(alt_path):
        bg_image_base64 = get_base64_image(alt_path)
    else:
        st.warning("⚠️ Background image not found. Using default background.")

css_style = f"""
<style>
    /* Game-themed background using PNG image - covers entire page */
    html, body {{
        margin: 0;
        padding: 0;
        height: 100%;
        overflow-x: hidden;
    }}
    
    .stApp {{
        background-image: url('data:image/png;base64,{bg_image_base64}');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        min-height: 100vh;
        height: 100%;
        position: relative;
        background-color: #1a1a2e;
    }}
    
    /* Ensure full page coverage */
    #root {{
        min-height: 100vh;
        background-image: url('data:image/png;base64,{bg_image_base64}');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    
    /* Overlay to ensure text visibility - lighter overlay */
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        min-height: 100vh;
        background: rgba(0, 0, 0, 0.1);
        z-index: 0;
        pointer-events: none;
    }}
    
    /* Remove any white backgrounds that might show at bottom */
    .main {{
        background: transparent !important;
        min-height: 100vh;
    }}
    
    /* Ensure footer area has background */
    footer {{
        background: transparent !important;
    }}

    /* Main container with transparent/glassmorphism background for white text visibility */
    .main .block-container {{
        background: rgba(0, 0, 0, 0.2) !important;
        backdrop-filter: blur(5px);
        -webkit-backdrop-filter: blur(5px);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.3);
        margin-top: 2rem;
        position: relative;
        z-index: 10 !important;
    }}
    
    /* Force all text in main container to be white */
    .main .block-container * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Exception: input field text should be black while typing */
    .main .block-container .stChatInput input {{
        color: #1a1a2e !important;
        text-shadow: none !important;
    }}
    
    /* Ensure main area is visible */
    .main {{
        background: transparent !important;
    }}
    
    /* Title styling - white color with shadow for visibility */
    h1 {{
        color: #ffffff !important;
        text-align: center;
        font-size: 3rem !important;
        font-weight: bold;
        text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.8) !important;
        background: none !important;
        -webkit-background-clip: unset !important;
        -webkit-text-fill-color: #ffffff !important;
        background-clip: unset !important;
    }}
    
    /* Make ALL text white - override everything except input */
    p, div, span, label, h2, h3, h4, h5, h6, a, li, td, th {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Override for input field - black text while typing */
    .stChatInput input {{
        color: #1a1a2e !important;
        text-shadow: none !important;
    }}
    
    /* Override for input placeholder - white */
    .stChatInput input::placeholder {{
        color: rgba(255, 255, 255, 0.8) !important;
        text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3) !important;
    }}
    
    /* All text in main content area - white */
    .main *:not(input):not(.stChatInput input) {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Override for white text in glassmorphism boxes */
    .header-glass-box h3,
    .header-glass-box p,
    .header-text-white {{
        color: #ffffff !important;
    }}
    
    /* Ensure header box text is white - strong override */
    .header-glass-box * {{
        color: #ffffff !important;
    }}
    
    /* Override any other styles for header text */
    div[style*="backdrop-filter"] h3,
    div[style*="backdrop-filter"] p {{
        color: #ffffff !important;
    }}
    
    /* Streamlit markdown text - ALL WHITE */
    .stMarkdown, .stMarkdown * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* All text elements - WHITE */
    .element-container, .stText, .stHeader, .stSubheader {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Sidebar text - WHITE */
    [data-testid="stSidebar"] * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Button text - keep white */
    .stButton > button {{
        color: white !important;
    }}

    /* Chat message styling - base style */
    [data-testid="stChatMessage"] {{
        border-radius: 15px;
        padding: 1rem;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }}
    
    /* User message - purple gradient with white text */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageUser"]) {{
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    }}
    
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageUser"]) * {{
        color: white !important;
    }}
    
    /* Assistant message - glassmorphism effect with white text */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAssistant"]) {{
        background: rgba(0, 0, 0, 0.3) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.3) !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3) !important;
    }}
    
    /* Force white text for all assistant message content with text shadow for visibility */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAssistant"]) * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Remove white backgrounds from assistant message containers */
    [data-testid="stChatMessage"] [data-testid="stChatMessageAssistant"],
    [data-testid="stChatMessage"] [data-testid="stChatMessageAssistant"] {{
        background: transparent !important;
    }}
    
    /* Ensure assistant message content area is transparent */
    [data-testid="stChatMessage"] [data-testid="stChatMessageContent"] {{
        background: transparent !important;
    }}
    
    /* Ensure chat message content is visible - white for assistant with shadow */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) [data-testid="stChatMessageContent"] {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) [data-testid="stChatMessageContent"] * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Assistant message text - ensure it's white with shadow */
    [data-testid="stChatMessage"] [data-testid="stChatMessageAssistant"] * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Assistant message markdown text - white with shadow - ULTRA SPECIFIC */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown *,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown p,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown div,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown span,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown strong,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown em,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown ul,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown li,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown h1,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown h2,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown h3,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown h4,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown h5,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown h6 {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Force white on any element inside assistant message - catch all */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) div[style*="color"] {{
        color: #ffffff !important;
    }}
    
    /* Override any inline styles that might set black text */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) [style*="color"] {{
        color: #ffffff !important;
    }}
    
    /* User message text - ensure it's white */
    [data-testid="stChatMessage"] [data-testid="stChatMessageUser"] * {{
        color: white !important;
    }}
    
    /* Chat message markdown - override for assistant messages */
    [data-testid="stChatMessage"] .stMarkdown {{
        color: inherit !important;
    }}
    
    [data-testid="stChatMessage"] .stMarkdown * {{
        color: inherit !important;
    }}
    
    /* Force white for assistant markdown - highest priority */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown {{
        color: #ffffff !important;
    }}
    
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAssistant"]) .stMarkdown * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}

    /* Chat input - CENTERED like ChatGPT, fixed at bottom middle with glassmorphism */
    .stChatInput {{
        position: fixed !important;
        bottom: 30px !important;
        left: 50% !important;
        transform: translateX(-50%) !important;
        width: 70% !important;
        max-width: 900px !important;
        min-width: 600px !important;
        background: rgba(0, 0, 0, 0.3) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border-radius: 30px !important;
        padding: 15px 25px !important;
        box-shadow: 0 4px 25px rgba(0, 0, 0, 0.4) !important;
        border: 1px solid rgba(255, 255, 255, 0.3) !important;
        z-index: 1000 !important;
    }}
    
    .stChatInput:focus-within {{
        border-color: rgba(255, 255, 255, 0.5) !important;
        box-shadow: 0 6px 30px rgba(255, 255, 255, 0.2) !important;
        transform: translateX(-50%) scale(1.02) !important;
        background: rgba(0, 0, 0, 0.4) !important;
    }}
    
    .stChatInput input {{
        color: #1a1a2e !important;
        font-size: 16px !important;
        padding: 12px 15px !important;
        text-align: center !important;
        background: rgba(255, 255, 255, 0.9) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border-radius: 20px !important;
        border: 1px solid rgba(255, 255, 255, 0.5) !important;
    }}
    
    .stChatInput input:focus {{
        background: rgba(255, 255, 255, 0.95) !important;
        border-color: rgba(255, 255, 255, 0.7) !important;
        color: #1a1a2e !important;
    }}
    
    .stChatInput input::placeholder {{
        color: rgba(255, 255, 255, 0.8) !important;
        opacity: 0.9 !important;
        text-align: center !important;
        font-size: 16px !important;
        text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3) !important;
    }}
    
    /* Chat input container - glassmorphism background */
    .stChatInput > div {{
        background: transparent !important;
    }}

    /* Hide sidebar completely */
    [data-testid="stSidebar"] {{
        display: none !important;
    }}
    
    /* Adjust main content to full width when sidebar is hidden */
    .main {{
        width: 100% !important;
        margin-left: 0 !important;
    }}
    
    .css-1d391kg {{
        display: none !important;
    }}

    /* Button styling */
    .stButton > button {{
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        transition: all 0.3s;
        font-weight: bold;
    }}

    .stButton > button:hover {{
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }}

    /* Ensure text in markdown is visible */
    .stMarkdown, .stMarkdown p, .stMarkdown div, .stMarkdown span {{
        color: #1a1a2e !important;
    }}
    
    /* Empty state text */
    .empty-state, .empty-state * {{
        color: #1a1a2e !important;
    }}
    
    /* Sidebar text */
    [data-testid="stSidebar"] * {{
        color: #1a1a2e !important;
    }}
    
    /* All Streamlit text elements */
    .stText, .stHeader, .stSubheader {{
        color: #1a1a2e !important;
    }}

    /* Add padding to bottom for fixed chat input */
    .main .block-container {{
        padding-bottom: 120px !important;
    }}

    /* Empty state message when no chat - white text */
    .empty-state {{
        text-align: center;
        padding: 60px 20px;
        color: #ffffff;
    }}
    
    .empty-state h2, .empty-state p {{
        color: #ffffff !important;
        text-shadow: 2px 2px 6px rgba(0, 0, 0, 0.8) !important;
    }}
    
    /* Assistant response text class - force white */
    .assistant-response-text {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    .assistant-response-text * {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
    
    .assistant-response-text p,
    .assistant-response-text div,
    .assistant-response-text span,
    .assistant-response-text strong,
    .assistant-response-text em,
    .assistant-response-text ul,
    .assistant-response-text li,
    .assistant-response-text h1,
    .assistant-response-text h2,
    .assistant-response-text h3,
    .assistant-response-text h4,
    .assistant-response-text h5,
    .assistant-response-text h6 {{
        color: #ffffff !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;
    }}
</style>
"""
st.markdown(css_style, unsafe_allow_html=True)

# Add JavaScript to force ALL text to white (except input fields)
st.markdown("""
<script>
(function() {
    function forceAllTextWhite() {
        // Force all text elements to white, except input fields
        const allTextElements = document.querySelectorAll('p, div, span, h1, h2, h3, h4, h5, h6, label, a, li, td, th, strong, em, .stMarkdown, .stText, .stHeader, .stSubheader');
        allTextElements.forEach(function(el) {
            // Skip if it's an input or inside an input
            if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA' || el.closest('.stChatInput input')) {
                return;
            }
            // Skip if it's already styled as input text
            if (el.closest('input')) {
                return;
            }
            el.style.setProperty('color', '#ffffff', 'important');
            el.style.setProperty('text-shadow', '1px 1px 3px rgba(0, 0, 0, 0.8)', 'important');
        });
        
        // Force all text in main container
        const mainContainer = document.querySelector('.main .block-container');
        if (mainContainer) {
            const mainText = mainContainer.querySelectorAll('*:not(input):not(.stChatInput input)');
            mainText.forEach(function(el) {
                if (el.tagName !== 'SCRIPT' && el.tagName !== 'STYLE' && el.tagName !== 'INPUT') {
                    el.style.setProperty('color', '#ffffff', 'important');
                    el.style.setProperty('text-shadow', '1px 1px 3px rgba(0, 0, 0, 0.8)', 'important');
                }
            });
        }
    }
    
    // Run immediately and on mutations
    forceAllTextWhite();
    setTimeout(forceAllTextWhite, 100);
    setTimeout(forceAllTextWhite, 500);
    setTimeout(forceAllTextWhite, 1000);
    
    // Watch for new content
    const observer = new MutationObserver(forceAllTextWhite);
    observer.observe(document.body, { childList: true, subtree: true });
})();
</script>
""", unsafe_allow_html=True)

# Initialize the agent - STANDALONE VERSION (works without notebook)
@st.cache_resource
def initialize_agent():
    """Initialize the game Q&A agent - standalone version"""
    import os
    from dotenv import load_dotenv
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
    
    # Try to import DuckDuckGoSearchRun with helpful error message
    try:
        from langchain_community.tools import DuckDuckGoSearchRun
    except ImportError as e:
        if "duckduckgo" in str(e).lower():
            st.error("""
            ❌ **Missing Package: duckduckgo-search**
            
            Please install it by running:
            ```
            pip install -U duckduckgo-search
            ```
            
            Or if using Anaconda:
            ```
            /opt/anaconda3/bin/pip install -U duckduckgo-search
            ```
            """)
            st.stop()
        else:
            raise
    
    # Load API key
    load_dotenv("api.env")
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        st.error("❌ OPENAI_API_KEY not found in api.env file!")
        st.stop()
    
    # Initialize LLM and tools
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=api_key
    )
    
    try:
        search = DuckDuckGoSearchRun()
        tools = [search]
    except ImportError as e:
        st.error(f"""
        ❌ **Error initializing search tool: {str(e)}**
        
        Please install the required package:
        ```
        pip install -U duckduckgo-search
        ```
        """)
        st.stop()
    
    system_prompt = """You are a knowledgeable and enthusiastic gaming expert assistant. Your role is to help users with questions about:

- Video games (all platforms: PC, console, mobile)
- Board games and tabletop games
- Card games
- Game mechanics, strategies, and tips
- Game reviews and recommendations
- Gaming history and trivia
- Game development and industry news

Guidelines:
- Be friendly, engaging, passionate and professional about games
- Provide accurate and helpful information
- If you need current information (like latest game releases, reviews, or news), use the search tool
- For specific game details, mechanics, or strategies, provide detailed explanations
- If asked about a game you're not familiar with, use the search tool to find current information
- Keep responses informative but concise when possible
- Feel free to share interesting facts or tips about games

Always be helpful and make gaming information accessible to everyone!"""
    
    # Try to create agent
    agent_executor = None
    try:
        from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        agent = create_openai_tools_agent(llm, tools, prompt)
        agent_executor = AgentExecutor(
            agent=agent,
            tools=tools,
            verbose=False,
            handle_parsing_errors=True
        )
    except:
        try:
            from langchain.agents import AgentExecutor, create_openai_tools_agent
            prompt = ChatPromptTemplate.from_messages([
                ("system", system_prompt),
                MessagesPlaceholder(variable_name="chat_history"),
                ("human", "{input}"),
                MessagesPlaceholder(variable_name="agent_scratchpad"),
            ])
            agent = create_openai_tools_agent(llm, tools, prompt)
            agent_executor = AgentExecutor(
                agent=agent,
                tools=tools,
                verbose=False,
                handle_parsing_errors=True
            )
        except:
            pass
    
    return llm, search, agent_executor, system_prompt

# Initialize agent
llm, search, agent_executor, system_prompt = initialize_agent()

# Chat history in session state
if "chat_history_messages" not in st.session_state:
    st.session_state.chat_history_messages = []

def invoke_with_memory(question):
    """Invoke agent with chat history - standalone version"""
    from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
    
    if agent_executor:
        valid_history = [msg for msg in st.session_state.chat_history_messages 
                        if isinstance(msg, (HumanMessage, AIMessage))]
        try:
            response = agent_executor.invoke({
                "input": question,
                "chat_history": valid_history
            })
            output = response["output"]
        except Exception as e:
            error_str = str(e).lower()
            if any(keyword in error_str for keyword in ["incompatible", "format", "role", "content"]):
                response = agent_executor.invoke({
                    "input": question,
                    "chat_history": []
                })
                output = response["output"]
            else:
                raise
    else:
        # Fallback: direct LLM call
        messages = [SystemMessage(content=system_prompt)]
        messages.extend([msg for msg in st.session_state.chat_history_messages if isinstance(msg, (HumanMessage, AIMessage))])
        messages.append(HumanMessage(content=question))
        
        if any(keyword in question.lower() for keyword in ['latest', 'recent', 'new', 'current', '2024', '2025']):
            search_result = search.run(question)
            messages.append(AIMessage(content=f"Search results: {search_result}"))
        
        response_obj = llm.invoke(messages)
        output = response_obj.content
    
    # Add to history
    user_msg = HumanMessage(content=str(question))
    ai_msg = AIMessage(content=str(output))
    
    st.session_state.chat_history_messages.append(user_msg)
    st.session_state.chat_history_messages.append(ai_msg)
    
    # Limit history size
    if len(st.session_state.chat_history_messages) > 20:
        st.session_state.chat_history_messages[:] = st.session_state.chat_history_messages[-20:]
    
    return {"output": output}

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Title and header with glassmorphism effect and white text
st.title("🎮 Game Q&A Assistant")
st.markdown("""
<div class="header-glass-box" style='text-align: center; margin-bottom: 30px; padding: 25px; background: rgba(0, 0, 0, 0.3); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border-radius: 20px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3); border: 1px solid rgba(255, 255, 255, 0.2);'>
    <h3 class="header-text-white" style='color: #ffffff !important; margin: 10px 0; font-weight: bold; text-shadow: 2px 2px 4px rgba(0,0,0,0.5);'>Ask me anything about games! 🎯🎲🃏</h3>
    <p class="header-text-white" style='font-size: 1.2em; color: #ffffff !important; margin: 5px 0; text-shadow: 1px 1px 3px rgba(0,0,0,0.5);'>Video games • Board games • Card games • Strategies • Reviews</p>
</div>
""", unsafe_allow_html=True)

selected_example = None


if st.button("🗑️ Clear Chat History", type="secondary"):
    st.session_state.messages = []
    st.session_state.chat_history_messages = []
    st.rerun()

if st.session_state.messages:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
          
            if message["role"] == "assistant":
                import re
                content = str(message["content"])
                
                content_html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
                content_html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', content_html)
                content_html = re.sub(r'\n', r'<br>', content_html)
                content_html = f'''
                <div class="assistant-response-text" style="color: #ffffff !important; text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;">
                    <p style="color: #ffffff !important; text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important; margin: 0;">{content_html}</p>
                </div>
                '''
                st.markdown(content_html, unsafe_allow_html=True)
            else:
                st.markdown(message["content"])
else:

    st.markdown("""
    <div class="empty-state">
        <h2 style='color: #ffffff; margin-bottom: 20px; text-shadow: 2px 2px 6px rgba(0,0,0,0.8);'>🎮 Welcome to Game Q&A Assistant!</h2>
        <p style='color: #ffffff; font-size: 1.1em; text-shadow: 1px 1px 4px rgba(0,0,0,0.8);'>Start a conversation by typing your question below 👇</p>
    </div>
    """, unsafe_allow_html=True)

# Handle example selection or user input
prompt = None
if selected_example:
    prompt = selected_example
elif user_input := st.chat_input("Ask me anything about games..."):
    prompt = user_input

# Process the prompt
if prompt:
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("🎮 Thinking..."):
            try:
                response = invoke_with_memory(prompt)
                answer = response.get("output", "Sorry, I couldn't generate a response.")
            except Exception as e:
                answer = f"❌ Error: {str(e)}"
                st.error(f"Error occurred: {e}")
        
        # Display answer with white text styling - convert markdown to HTML first
        import re
        # Convert markdown to HTML while preserving white text
        # Replace markdown bold/italic with HTML
        answer_html = str(answer)
        answer_html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', answer_html)
        answer_html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', answer_html)
        answer_html = re.sub(r'\n', r'<br>', answer_html)
        
        # Wrap in div with white text and all possible selectors
        answer_html = f'''
        <div class="assistant-response-text" style="color: #ffffff !important; text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important;">
            <p style="color: #ffffff !important; text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8) !important; margin: 0;">{answer_html}</p>
        </div>
        '''
        st.markdown(answer_html, unsafe_allow_html=True)
        st.session_state.messages.append({"role": "assistant", "content": answer})

    # Rerun to show the new messages
    if selected_example:
        st.rerun()

