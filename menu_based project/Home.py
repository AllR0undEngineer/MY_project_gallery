import streamlit as st
from PIL import Image

# Set page config
st.set_page_config(page_title="🚀 Project Gallery", layout="wide", initial_sidebar_state="expanded")

# Inject custom CSS for dark theme, navbar, cards, and sidebar
st.markdown("""
    <style>
        /* Main app background */
        .stApp {
            background-color: #0a0a0a;
            color: #ffffff;
        }
        
        /* Hide default Streamlit elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Navbar */
        .navbar {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1.5rem;
            text-align: center;
            color: white;
            font-size: 2rem;
            font-weight: bold;
            box-shadow: 0 4px 20px rgba(102, 126, 234, 0.3);
            margin-bottom: 40px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
        }

        /* Cards */
        .card {
            background: linear-gradient(145deg, #1a1a1a, #2d2d2d);
            padding: 20px;
            margin: 15px;
            border-radius: 20px;
            border: 1px solid #333;
            box-shadow: 
                0 8px 32px rgba(0, 0, 0, 0.3),
                inset 0 1px 0 rgba(255, 255, 255, 0.1);
            text-align: center;
            transition: all 0.3s ease;
            height: 250px;
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        
        .card::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
            transition: left 0.5s;
        }
        
        .card:hover::before {
            left: 100%;
        }
        
        .card:hover {
            transform: translateY(-10px) scale(1.02);
            box-shadow: 
                0 15px 40px rgba(102, 126, 234, 0.2),
                inset 0 1px 0 rgba(255, 255, 255, 0.2);
            border-color: #667eea;
        }
        
        .card-emoji {
            font-size: 2.5rem;
            margin-bottom: 10px;
            display: block;
        }
        
        .card-title {
            font-size: 1.2rem;
            color: #667eea;
            margin-bottom: 10px;
            font-weight: 600;
        }
        
        .card-desc {
            font-size: 0.9rem;
            color: #cccccc;
            line-height: 1.3;
            text-align: center;
            word-wrap: break-word;
            overflow-wrap: break-word;
        }

        /* Sidebar styling */
        .css-1d391kg {
            background-color: #1a1a1a;
        }
        
        .css-1lcbmhc {
            background-color: #1a1a1a;
        }
        
        .sidebar .sidebar-content {
            background: linear-gradient(180deg, #1a1a1a 0%, #2d2d2d 100%);
            border-right: 2px solid #333;
        }
        
        /* Main content area */
        .block-container {
            background-color: #0a0a0a;
            padding-top: 2rem;
        }
        
        /* Header text styling */
        .main-header {
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            text-align: center;
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 20px;
        }
        
        .sub-header {
            color: #cccccc;
            text-align: center;
            font-size: 1.1rem;
            margin-bottom: 40px;
            opacity: 0.9;
        }
        
        /* Sidebar title styling */
        .sidebar-title {
            color: #667eea !important;
            font-size: 1.4rem !important;
            font-weight: bold !important;
            margin-bottom: 20px !important;
        }
        
        /* Text color overrides */
        .stMarkdown, .stText, p, h1, h2, h3 {
            color: #ffffff !important;
        }
    </style>
""", unsafe_allow_html=True)

# Navbar with logo
logo_path = "priyansh-high-resolution-logo-removebg-preview2.png"
try:
    image = Image.open(logo_path)
    st.markdown(f"""
        <div class="navbar">
            🌟 My Project Gallery 🚀
        </div>
    """, unsafe_allow_html=True)
except:
    st.markdown(f"""
        <div class="navbar">
            🌟 My Project Gallery 🚀
        </div>
    """, unsafe_allow_html=True)

# Main page content - Project Cards
st.markdown('<h2 class="main-header">✨ Explore My Projects ✨</h2>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">🎯 Click on a category from the sidebar to explore specific tools, apps, and mini-projects in each domain 🎯</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 1, 1], gap="large")

with col1:
    st.markdown("""
    <div class="card">
        <span class="card-emoji">🐍</span>
        <div class="card-title">Python Projects</div>
        <div class="card-desc">Mini apps showcasing Python scripting and automation capabilities with powerful libraries.</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <span class="card-emoji">🤖</span>
        <div class="card-title">GenAI & ML Projects</div>
        <div class="card-desc">Explore AI-powered tools like salary prediction, sentiment analysis, and cutting-edge ML models.</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <span class="card-emoji">🐳</span>
        <div class="card-title">Docker & Linux Tasks</div>
        <div class="card-desc">Control Docker containers and practice Linux commands directly from your browser interface.</div>
    </div>
    """, unsafe_allow_html=True)

col4, col5, col6 = st.columns([1, 1, 1], gap="large")

with col4:
    st.markdown("""
    <div class="card">
        <span class="card-emoji">📝</span>
        <div class="card-title">Blog Page</div>
        <div class="card-desc">Technical and project blogs explaining AI, DevOps, and scripting work with detailed insights.</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="card">
        <span class="card-emoji">🎭</span>
        <div class="card-title">AI Assistant Tools</div>
        <div class="card-desc">Gemini-based legal advice, meme generation, and AI doctor simulation powered by LLMs.</div>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="card">
        <span class="card-emoji">🔧</span>
        <div class="card-title">More Utilities</div>
        <div class="card-desc">Extra tools, experiments, and innovative test projects from my coding archive collection.</div>
    </div>
    """, unsafe_allow_html=True)

# Enhanced sidebar
st.sidebar.markdown('<h1 class="sidebar-title">📚 Project Gallery</h1>', unsafe_allow_html=True)
st.sidebar.markdown("---")
st.sidebar.markdown("🎨 **Navigation Menu**")
st.sidebar.markdown("Use the options below to explore different project categories:")
st.sidebar.markdown("")
st.sidebar.info("💡 **Tip**: Hover over the cards above to see the interactive effects!")
st.sidebar.markdown("")
st.sidebar.success("🚀 **Ready to explore?** Each category contains multiple projects and tools!")