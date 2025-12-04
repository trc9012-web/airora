import streamlit as st
import time
import plotly.graph_objects as go

# --- Configuration & Design System ---
st.set_page_config(
    page_title="Airora",
    page_icon="🌌",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Colors
COLOR_PRIMARY = "#3B82F6"  # Airora Blue
COLOR_BG = "#FFFFFF"
COLOR_TEXT = "#1F2937"

# Custom CSS
st.markdown(f"""
<style>
    /* Global Reset & Font */
    .stApp {{
        background-color: {COLOR_BG};
        color: {COLOR_TEXT};
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }}
    
    /* Hide Streamlit Elements */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    /* Card Styling */
    .topic-card {{
        background-color: white;
        border: 1px solid #E5E7EB;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s;
        height: 100%;
    }}
    .topic-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        border-color: {COLOR_PRIMARY};
    }}
    .tag {{
        display: inline-block;
        padding: 4px 8px;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-bottom: 8px;
    }}
    .tag-hot {{ background-color: #FEE2E2; color: #EF4444; }}
    .tag-eco {{ background-color: #D1FAE5; color: #10B981; }}
    .tag-tech {{ background-color: #DBEAFE; color: #3B82F6; }}
    
    /* Chat Styling */
    .chat-bubble {{
        padding: 12px 16px;
        border-radius: 16px;
        margin-bottom: 12px;
        max-width: 80%;
        line-height: 1.5;
        font-size: 0.95rem;
    }}
    .chat-ai {{
        background-color: #EFF6FF; /* Light Blue */
        color: #1E3A8A;
        border-top-left-radius: 4px;
        margin-right: auto;
    }}
    .chat-user {{
        background-color: #F3F4F6; /* Gray */
        color: #1F2937;
        border-top-right-radius: 4px;
        margin-left: auto;
    }}
    .chat-guide {{
        background-color: #FFFBEB; /* Yellow/Amber */
        border: 1px solid #FCD34D;
        color: #92400E;
        border-radius: 8px;
        padding: 12px;
        margin: 16px 0;
        font-size: 0.9rem;
        display: flex;
        align-items: start;
    }}
    
    /* Report Styling */
    .score-card {{
        text-align: center;
        padding: 30px;
        background: linear-gradient(135deg, #3B82F6 0%, #2563EB 100%);
        color: white;
        border-radius: 20px;
        margin-bottom: 24px;
    }}
    .score-val {{ font-size: 3rem; font-weight: 800; }}
    .score-label {{ font-size: 1rem; opacity: 0.9; }}
    
    /* Button Styling */
    .stButton > button {{
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.5rem 1rem;
    }}
</style>
""", unsafe_allow_html=True)

# --- State Management ---
if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'topic' not in st.session_state:
    st.session_state.topic = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'turn_count' not in st.session_state:
    st.session_state.turn_count = 0

# --- Scenarios (Hardcoded) ---
SCENARIOS = {
    "촉법소년": [
        {"role": "ai", "content": "반갑습니다. '촉법소년 연령 하향' 이슈에 대해 어떻게 생각하시나요?"},
        # User Turn 1 (Placeholder)
        {"role": "ai", "content": "범죄의 흉포화에 대한 우려 때문에 찬성하시는군요. 그렇다면 '처벌 강화'가 실제 '범죄율 감소'로 이어진다는 근거에 대해서는 어떻게 생각하시나요?"},
        # User Turn 2 (Placeholder)
        {"role": "guide", "content": "💡 [팩트] 통계청 자료에 따르면 처벌 강화와 소년범죄 감소의 상관관계는 명확하지 않다는 연구도 있습니다. 다른 대안은 없을까요?"},
        {"role": "ai", "content": "통계적으로 명확하지 않다는 점을 고려할 때, 처벌보다는 교화 시스템 개선이 더 중요할 수도 있지 않을까요?"}
    ]
}

# --- Helper Functions ---
def navigate_to(page):
    st.session_state.page = page
    st.rerun()

def set_topic(topic):
    st.session_state.topic = topic
    st.session_state.chat_history = []
    st.session_state.turn_count = 0
    # Initialize with first AI message
    first_msg = SCENARIOS.get(topic, SCENARIOS["촉법소년"])[0]
    st.session_state.chat_history.append(first_msg)
    navigate_to('debate')

# --- Page Renders ---

def render_home():
    st.markdown("<div style='text-align: center; margin-bottom: 40px;'>", unsafe_allow_html=True)
    st.title("Airora")
    st.markdown("<p style='color: #6B7280;'>AI와 함께 세상의 맥락을 읽다</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown(f"<h5>👋 안녕하세요, User님. 오늘의 논리력을 키워보세요.</h5>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="topic-card">
            <span class="tag tag-hot">🔥 Politics</span>
            <h3>촉법소년 연령 하향, 필요한가?</h3>
            <p style="color: #6B7280; font-size: 0.9rem;">소년 범죄의 흉포화 vs 교화의 기회</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("토론 시작하기", key="btn_1"):
            set_topic("촉법소년")

    with col2:
        st.markdown("""
        <div class="topic-card">
            <span class="tag tag-eco">💰 Economy</span>
            <h3>기본소득 도입, 시기상조인가?</h3>
            <p style="color: #6B7280; font-size: 0.9rem;">전국민 보편 복지 vs 재정 부담</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("토론 시작하기", key="btn_2"):
            set_topic("기본소득")

    with col3:
        st.markdown("""
        <div class="topic-card">
            <span class="tag tag-tech">🤖 Tech</span>
            <h3>AI 창작물 저작권 인정해야 하나?</h3>
            <p style="color: #6B7280; font-size: 0.9rem;">창작의 혁신 vs 인간 고유성 침해</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("토론 시작하기", key="btn_3"):
            set_topic("AI저작권")

def render_debate():
    # Header
    c1, c2 = st.columns([3, 1])
    with c1:
        st.subheader(f"💬 {st.session_state.topic}")
    with c2:
        if st.button("토론 종료", type="primary"):
            navigate_to('report')
    
    st.markdown("---")

    # Chat Area
    chat_container = st.container()
    
    with chat_container:
        for msg in st.session_state.chat_history:
            if msg["role"] == "ai":
                st.markdown(f"""
                <div style="display: flex; align-items: flex-start;">
                    <div style="font-size: 1.5rem; margin-right: 8px;">🤖</div>
                    <div class="chat-bubble chat-ai">
                        <b>Airora</b><br>{msg['content']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            elif msg["role"] == "user":
                st.markdown(f"""
                <div style="display: flex; justify-content: flex-end;">
                    <div class="chat-bubble chat-user">
                        {msg['content']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            elif msg["role"] == "guide":
                st.markdown(f"""
                <div class="chat-guide">
                    <div style="margin-right: 8px;">💡</div>
                    <div>{msg['content']}</div>
                </div>
                """, unsafe_allow_html=True)

    # Input Area
    with st.form(key="chat_form", clear_on_submit=True):
        user_input = st.text_input("의견을 입력하세요...", key="user_input_widget")
        cols = st.columns([4, 1])
        with cols[1]:
            submit_btn = st.form_submit_button("전송")
    
    if submit_btn and user_input:
        # 1. Append User Message
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        st.rerun()

    # Logic to trigger AI response after rerun
    if st.session_state.chat_history and st.session_state.chat_history[-1]["role"] == "user":
        with chat_container:
            with st.spinner("Airora가 답변을 생각 중입니다..."):
                time.sleep(1.5)  # Simulate thinking
        
        # Get next AI response from scenario
        scenario = SCENARIOS.get(st.session_state.topic, SCENARIOS["촉법소년"])
        current_turn = st.session_state.turn_count
        
        # Logic to fetch next messages (AI or Guide + AI)
        # Simple hardcoded sequence for demo
        # Turn 0: AI (Already init) -> User -> Turn 1: AI
        # Turn 1: AI -> User -> Turn 2: Guide + AI
        
        st.session_state.turn_count += 1
        next_idx = st.session_state.turn_count
        
        # Hardcoded mapping for demo flow
        if next_idx == 1:
            st.session_state.chat_history.append(scenario[1])
        elif next_idx == 2:
            st.session_state.chat_history.append(scenario[2]) # Guide
            time.sleep(1)
            st.session_state.chat_history.append(scenario[3]) # AI
            
        st.rerun()

def render_report():
    st.markdown("""
    <div class="score-card">
        <div class="score-label">오늘의 논리력</div>
        <div class="score-val">A- <span style="font-size: 1.5rem; font-weight: normal;">(85점)</span></div>
        <div style="margin-top: 10px; font-size: 1.1rem;">토론 건전성: <b>Clean ✨</b></div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns([1, 1])
    
    with c1:
        st.subheader("📝 3줄 요약")
        st.info("✅ **주장:** 촉법소년 연령 하향 찬성")
        st.warning("📊 **근거:** 소년 범죄의 흉포화")
        st.error("💡 **AI 피드백:** 데이터 기반의 근거 보강이 필요함")

    with c2:
        st.subheader("📊 논리력 분석")
        
        # Radar Chart
        categories = ['논리성', '유연성', '어휘력', '팩트', '태도']
        r_values = [80, 70, 90, 60, 95]
        
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=r_values,
            theta=categories,
            fill='toself',
            name='My Stats',
            line_color=COLOR_PRIMARY
        ))
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=False,
            margin=dict(l=20, r=20, t=20, b=20),
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    
    b1, b2 = st.columns(2)
    with b1:
        st.button("📥 리포트 공유하기")
    with b2:
        if st.button("🏠 홈으로 돌아가기"):
            st.session_state.topic = None
            st.session_state.chat_history = []
            st.session_state.turn_count = 0
            navigate_to('home')

# --- Main Router ---
if st.session_state.page == 'home':
    render_home()
elif st.session_state.page == 'debate':
    render_debate()
elif st.session_state.page == 'report':
    render_report()
