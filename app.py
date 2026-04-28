import streamlit as st
from calculator import Calculator


# Page config
st.set_page_config(
    page_title="Calculator Pro",
    page_icon="🧮",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS — PROFESSIONAL CALCULATOR STYLING
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@400;600&display=swap');
    
    .main { padding: 1rem; max-width: 500px !important; margin: 0 auto; }
    
    /* DISPLAY SCREEN */
    .calc-display {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        border: 2px solid #0f3460;
        box-shadow: inset 0 2px 10px rgba(0,0,0,0.5), 0 4px 20px rgba(15, 52, 96, 0.3);
        min-height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: flex-end;
        align-items: flex-end;
    }
    .calc-expression {
        font-family: 'Inter', sans-serif;
        color: #a0a0a0;
        font-size: 1rem;
        min-height: 1.5rem;
        word-break: break-all;
        text-align: right;
        width: 100%;
    }
    .calc-result {
        font-family: 'Orbitron', monospace;
        color: #00d4ff;
        font-size: 2.8rem;
        font-weight: 900;
        text-shadow: 0 0 20px rgba(0, 212, 255, 0.4);
        text-align: right;
        width: 100%;
        line-height: 1.2;
    }
    
    /* BUTTON GRID */
    .calc-btn {
        background: linear-gradient(145deg, #2a2a4a, #1f1f3a);
        border: none;
        border-radius: 12px;
        color: #e0e0e0;
        font-family: 'Orbitron', sans-serif;
        font-size: 1.3rem;
        font-weight: 700;
        padding: 1rem 0.5rem;
        cursor: pointer;
        transition: all 0.15s ease;
        box-shadow: 0 4px 0 #151530, 0 6px 10px rgba(0,0,0,0.3);
        width: 100%;
        height: 100%;
        min-height: 60px;
    }
    .calc-btn:hover {
        transform: translateY(2px);
        box-shadow: 0 2px 0 #151530, 0 3px 6px rgba(0,0,0,0.3);
        background: linear-gradient(145deg, #353560, #2a2a4a);
    }
    .calc-btn:active {
        transform: translateY(4px);
        box-shadow: 0 0 0 #151530, inset 0 2px 5px rgba(0,0,0,0.3);
    }
    
    /* OPERATOR BUTTONS */
    .calc-btn-op {
        background: linear-gradient(145deg, #ff6b35, #e85d04);
        color: white;
        box-shadow: 0 4px 0 #c44d00, 0 6px 10px rgba(232, 93, 4, 0.3);
    }
    .calc-btn-op:hover {
        background: linear-gradient(145deg, #ff7f50, #ff6b35);
        box-shadow: 0 2px 0 #c44d00, 0 3px 6px rgba(232, 93, 4, 0.3);
    }
    .calc-btn-op:active {
        box-shadow: 0 0 0 #c44d00, inset 0 2px 5px rgba(0,0,0,0.3);
    }
    
    /* FUNCTION BUTTONS */
    .calc-btn-fn {
        background: linear-gradient(145deg, #4361ee, #3a0ca3);
        color: white;
        font-size: 0.95rem;
        box-shadow: 0 4px 0 #2d0096, 0 6px 10px rgba(67, 97, 238, 0.3);
    }
    .calc-btn-fn:hover {
        background: linear-gradient(145deg, #4cc9f0, #4361ee);
        box-shadow: 0 2px 0 #2d0096, 0 3px 6px rgba(67, 97, 238, 0.3);
    }
    .calc-btn-fn:active {
        box-shadow: 0 0 0 #2d0096, inset 0 2px 5px rgba(0,0,0,0.3);
    }
    
    /* EQUALS BUTTON */
    .calc-btn-eq {
        background: linear-gradient(145deg, #06d6a0, #048a81);
        color: white;
        box-shadow: 0 4px 0 #036666, 0 6px 10px rgba(6, 214, 160, 0.3);
    }
    .calc-btn-eq:hover {
        background: linear-gradient(145deg, #0be9b6, #06d6a0);
        box-shadow: 0 2px 0 #036666, 0 3px 6px rgba(6, 214, 160, 0.3);
    }
    .calc-btn-eq:active {
        box-shadow: 0 0 0 #036666, inset 0 2px 5px rgba(0,0,0,0.3);
    }
    
    /* CLEAR BUTTON */
    .calc-btn-clr {
        background: linear-gradient(145deg, #ef476f, #d90429);
        color: white;
        box-shadow: 0 4px 0 #9d0208, 0 6px 10px rgba(239, 71, 111, 0.3);
    }
    .calc-btn-clr:hover {
        background: linear-gradient(145deg, #ff5c85, #ef476f);
        box-shadow: 0 2px 0 #9d0208, 0 3px 6px rgba(239, 71, 111, 0.3);
    }
    .calc-btn-clr:active {
        box-shadow: 0 0 0 #9d0208, inset 0 2px 5px rgba(0,0,0,0.3);
    }
    
    /* ZERO BUTTON (double width) */
    .calc-btn-zero {
        grid-column: span 2;
    }
    
    /* HISTORY */
    .history-item {
        padding: 0.6rem 1rem;
        margin: 0.3rem 0;
        background: linear-gradient(90deg, #1a1a2e, #16213e);
        border-radius: 8px;
        border-left: 3px solid #00d4ff;
        font-family: 'Orbitron', monospace;
        font-size: 0.9rem;
        color: #e0e0e0;
    }
    .history-result {
        color: #00d4ff;
        font-weight: 700;
    }
    
    /* ERROR DISPLAY */
    .calc-error {
        font-family: 'Orbitron', monospace;
        color: #ef476f;
        font-size: 1.5rem;
        font-weight: 700;
        text-shadow: 0 0 10px rgba(239, 71, 111, 0.4);
    }
    
    /* HIDE STREAMLIT DEFAULTS */
    div[data-testid="stVerticalBlock"] { gap: 0.4rem; }
    .st-emotion-cache-1kyxreq { display: none; }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'calculator' not in st.session_state:
    st.session_state.calculator = Calculator()
if 'display' not in st.session_state:
    st.session_state.display = ""
if 'expression' not in st.session_state:
    st.session_state.expression = ""
if 'result' not in st.session_state:
    st.session_state.result = ""
if 'error' not in st.session_state:
    st.session_state.error = ""

calc = st.session_state.calculator

# Sidebar
with st.sidebar:
    st.title("🧮 Calculator Pro")
    st.markdown("---")
    
    st.subheader("Functions")
    st.markdown("""
    `sin` `cos` `tan` `sqrt` `log` `ln` `abs` `deg` `rad` `factorial`
    
    **Constants:** `pi` `e`
    """)
    
    st.markdown("---")
    if st.button("🗑️ Clear History", use_container_width=True):
        calc.clear_history()
        st.rerun()
    
    stats = calc.get_stats()
    st.markdown(f"""
    **Stats**
    - Total: {stats['total']}
    - ✅ {stats['successful']}
    - ❌ {stats['failed']}
    """)

# MAIN CALCULATOR INTERFACE
st.title("🧮 Calculator")

# DISPLAY SCREEN
expr_display = st.session_state.expression if st.session_state.expression else " "
result_display = st.session_state.result if st.session_state.result else "0"
error_display = st.session_state.error

if error_display:
    display_html = f"""
    <div class="calc-display">
        <div class="calc-expression">{expr_display}</div>
        <div class="calc-error">{error_display}</div>
    </div>
    """
else:
    display_html = f"""
    <div class="calc-display">
        <div class="calc-expression">{expr_display}</div>
        <div class="calc-result">{result_display}</div>
    </div>
    """
st.markdown(display_html, unsafe_allow_html=True)

# BUTTON HANDLER
def press(key):
    if key == 'C':
        st.session_state.display = ""
        st.session_state.expression = ""
        st.session_state.result = ""
        st.session_state.error = ""
    elif key == '⌫':
        st.session_state.display = st.session_state.display[:-1]
        st.session_state.expression = st.session_state.expression[:-1]
        st.session_state.error = ""
    elif key == '=':
        if st.session_state.expression:
            result = calc.evaluate(st.session_state.expression)
            if result.startswith("Error"):
                st.session_state.error = result
                st.session_state.result = ""
            else:
                st.session_state.result = result
                st.session_state.error = ""
    else:
        st.session_state.display += key
        st.session_state.expression += key
        st.session_state.error = ""
    st.rerun()

# BUTTON GRID LAYOUT
# Row 1: Functions
cols = st.columns(5)
buttons_row1 = [
    ('sin(', 'calc-btn-fn'), ('cos(', 'calc-btn-fn'), ('tan(', 'calc-btn-fn'), ('log(', 'calc-btn-fn'), ('ln(', 'calc-btn-fn')
]
for col, (btn, cls) in zip(cols, buttons_row1):
    with col:
        if st.button(btn, key=f"btn_{btn}", use_container_width=True):
            press(btn)

# Row 2: More Functions
cols = st.columns(5)
buttons_row2 = [
    ('sqrt(', 'calc-btn-fn'), ('abs(', 'calc-btn-fn'), ('deg(', 'calc-btn-fn'), ('rad(', 'calc-btn-fn'), ('factorial(', 'calc-btn-fn')
]
for col, (btn, cls) in zip(cols, buttons_row2):
    with col:
        if st.button(btn, key=f"btn2_{btn}", use_container_width=True):
            press(btn)

st.markdown("---")

# Row 3: Clear, parentheses, pi, e, divide
cols = st.columns(5)
buttons_row3 = [
    ('C', 'calc-btn-clr'), ('(', 'calc-btn-op'), (')', 'calc-btn-op'), ('pi', 'calc-btn-fn'), ('/', 'calc-btn-op')
]
for col, (btn, cls) in zip(cols, buttons_row3):
    with col:
        if st.button(btn, key=f"btn3_{btn}", use_container_width=True):
            press(btn)

# Row 4: 7 8 9 * 
cols = st.columns(5)
buttons_row4 = [
    ('7', 'calc-btn'), ('8', 'calc-btn'), ('9', 'calc-btn'), ('**', 'calc-btn-op'), ('*', 'calc-btn-op')
]
for col, (btn, cls) in zip(cols, buttons_row4):
    with col:
        if st.button(btn, key=f"btn4_{btn}", use_container_width=True):
            press(btn)

# Row 5: 4 5 6 - %
cols = st.columns(5)
buttons_row5 = [
    ('4', 'calc-btn'), ('5', 'calc-btn'), ('6', 'calc-btn'), ('%', 'calc-btn-op'), ('-', 'calc-btn-op')
]
for col, (btn, cls) in zip(cols, buttons_row5):
    with col:
        if st.button(btn, key=f"btn5_{btn}", use_container_width=True):
            press(btn)

# Row 6: 1 2 3 + ⌫
cols = st.columns(5)
buttons_row6 = [
    ('1', 'calc-btn'), ('2', 'calc-btn'), ('3', 'calc-btn'), ('+', 'calc-btn-op'), ('⌫', 'calc-btn-clr')
]
for col, (btn, cls) in zip(cols, buttons_row6):
    with col:
        if st.button(btn, key=f"btn6_{btn}", use_container_width=True):
            press(btn)

# Row 7: 0 . e =
cols = st.columns(5)
buttons_row7 = [
    ('0', 'calc-btn'), ('.', 'calc-btn'), ('e', 'calc-btn-fn'), ('//', 'calc-btn-op'), ('=', 'calc-btn-eq')
]
for col, (btn, cls) in zip(cols, buttons_row7):
    with col:
        if st.button(btn, key=f"btn7_{btn}", use_container_width=True):
            press(btn)

# HISTORY SECTION
st.markdown("---")
st.subheader("📜 History")

history = calc.get_history(limit=15)
if not history:
    st.info("No calculations yet.")
else:
    for item in reversed(history):
        icon = "✅" if item.success else "❌"
        st.markdown(f"""
        <div class="history-item">
            <small>{item.timestamp}</small> {icon} {item.expression} 
            <span class="history-result">= {item.result}</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.caption("Built with Python & Streamlit | Run `python cli.py` for terminal mode")