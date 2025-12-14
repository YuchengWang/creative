import streamlit as st
import pandas as pd
import time
import datetime
import plotly.express as px
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="CreativeFlow",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS (THEME: LUMINOUS VOID) ---
st.markdown("""
<style>
    /* Global Background */
    .stApp {
        background-color: #0a0a0a;
        color: #e0e0e0;
    }
    
    /* Typography */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        color: #ffffff;
        font-weight: 300;
    }
    
    h1 {
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.5);
    }
    
    /* Glassmorphism Cards */
    .css-1r6slb0, .stCard {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        transition: all 0.3s ease;
    }
    
    /* Neon Accents */
    .stButton>button {
        background: transparent;
        border: 1px solid #00ffff;
        color: #00ffff;
        border-radius: 20px;
        transition: all 0.3s ease;
        box-shadow: 0 0 5px rgba(0, 255, 255, 0.2);
    }
    
    .stButton>button:hover {
        background: rgba(0, 255, 255, 0.1);
        box-shadow: 0 0 15px rgba(0, 255, 255, 0.6);
        color: #ffffff;
    }
    
    /* Sliders */
    .stSlider > div > div > div > div {
        background-color: #ff00ff;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #050505;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# --- SESSION STATE INITIALIZATION ---
if 'goal' not in st.session_state:
    st.session_state.goal = ""
if 'timer_active' not in st.session_state:
    st.session_state.timer_active = False
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'journal_entries' not in st.session_state:
    st.session_state.journal_entries = []

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.title("🌌 CreativeFlow")
    st.markdown("---")
    page = st.radio("Navigation", ["Dashboard", "Flow Generator", "Curiosity Journal", "Energy Audit"])
    
    st.markdown("---")
    st.markdown("*”It is impossible to be creative without having first internalized a domain.”*")

# --- PAGES ---

def page_dashboard():
    st.title("Hub")
    
    # Goal Section
    st.markdown("### 🎯 Daily North Star")
    if not st.session_state.goal:
        with st.form("goal_form"):
            goal_input = st.text_input("What is your ONE specific goal for today?", placeholder="e.g., Write the intro for Chapter 3")
            submitted = st.form_submit_button("Lock Goal")
            if submitted and goal_input:
                st.session_state.goal = goal_input
    
    if st.session_state.goal:
        st.info(f"**CURRENT MISSION:** {st.session_state.goal}")
        if st.button("Clear Goal"):
            st.session_state.goal = ""
            st.rerun()

    # Metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Flow Sessions", "3", "+1")
    with col2:
        st.metric("Curiosity Streak", "5 Days", "Is on fire!")
    with col3:
        st.metric("Avg. Flow State", "8/10", "High")

def page_flow_generator():
    st.title("Flow Generator")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Calibration")
        challenge = st.slider("Challenge Level", 1, 10, 5)
        skill = st.slider("Skill Level", 1, 10, 5)
        
        # Feedback logic based on Csikszentmihalyi
        if challenge > skill + 2:
            st.warning("⚠️ Anxiety Zone: Break the task down.")
        elif skill > challenge + 2:
            st.warning("💤 Boredom Zone: Add constraints or complexity.")
        else:
            st.success("🌊 Flow Channel: Conditions optimal.")

    with col2:
        st.markdown("### Deep Work Session")
        if not st.session_state.timer_active:
            if st.button("Initiate Flow (25m)"):
                st.session_state.timer_active = True
                st.session_state.start_time = time.time()
                st.rerun()
        else:
            elapsed = time.time() - st.session_state.start_time
            remaining = (25 * 60) - elapsed
            
            if remaining > 0:
                mins, secs = divmod(int(remaining), 60)
                st.markdown(f"# ⏳ {mins:02d}:{secs:02d}")
                st.progress(1 - (remaining / (25 * 60)))
                if st.button("Abort Session"):
                    st.session_state.timer_active = False
                    st.rerun()
                time.sleep(1)
                st.rerun()
            else:
                st.balloons()
                st.success("Session Complete!")
                st.session_state.timer_active = False

def page_journal():
    st.title("Curiosity Catalyst")
    
    st.markdown("> *“Try to be surprised by something every day.”*")
    
    with st.form("journal_form"):
        surprise = st.text_area("What surprised you today?", height=100)
        action = st.text_input("How did you surprise someone else?")
        submitted = st.form_submit_button("Log Entry")
        
        if submitted:
            entry = {
                "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                "surprise": surprise,
                "action": action
            }
            st.session_state.journal_entries.append(entry)
            st.success("Entry logged.")
    
    st.markdown("### Recent Entries")
    for entry in reversed(st.session_state.journal_entries):
        with st.expander(f"📅 {entry['date']}"):
            st.write(f"**Surprise:** {entry['surprise']}")
            st.write(f"**Action:** {entry['action']}")

def page_audit():
    st.title("Energy Audit")
    st.markdown("Visualize your psychic energy expenditure.")
    
    # Mock Data
    data = pd.DataFrame({
        'Activity': ['Writing', 'Meetings', 'Email', 'Coding', 'Social Media'],
        'Energy Impact': [8, -4, -2, 9, -5],
        'Type': ['Flow', 'Drudgery', 'Drudgery', 'Flow', 'Drudgery']
    })
    
    fig = px.bar(
        data, 
        x='Activity', 
        y='Energy Impact', 
        color='Type',
        color_discrete_map={'Flow': '#00ffff', 'Drudgery': '#ff00ff'},
        title="Weekly Energy Balance"
    )
    
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='#e0e0e0'
    )
    
    st.plotly_chart(fig, use_container_width=True)

# --- ROUTER ---
if page == "Dashboard":
    page_dashboard()
elif page == "Flow Generator":
    page_flow_generator()
elif page == "Curiosity Journal":
    page_journal()
elif page == "Energy Audit":
    page_audit()

