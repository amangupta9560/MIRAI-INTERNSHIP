import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import re
import math
import pandas as pd

# Set page config
st.set_page_config(
    page_title="NexCalc | Advanced Scientific & AI/ML Calculator",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for the clean light-themed UI (High contrast, highly legible, and mobile responsive)
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap');

/* Main background and font resets */
html, body, [class*="css"], .stApp {
    font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif;
    background-color: #f8fafc;
    color: #0f172a;
}

/* Sidebar styling */
section[data-testid="stSidebar"] {
    background-color: #f1f5f9 !important;
    border-right: 1px solid #e2e8f0 !important;
}

/* Custom cards */
.calc-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
    margin-bottom: 20px;
    transition: border-color 0.2s ease;
}

.calc-card:hover {
    border-color: #cbd5e1;
}

/* Accent top border for cards */
.accent-top {
    border-top: 3px solid #2563eb;
}

/* Premium Header Text */
.title-gradient {
    color: #1e3a8a;
    font-weight: 800;
    letter-spacing: -0.04em;
}

/* Display Box */
.display-box {
    background-color: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 12px;
    padding: 20px;
    min-height: 100px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-end;
    text-align: right;
    box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.03);
    margin-bottom: 20px;
    word-break: break-all;
}

.display-expr {
    font-family: 'JetBrains Mono', monospace;
    font-size: 16px;
    color: #475569;
    min-height: 22px;
    margin-bottom: 4px;
}

.display-res {
    font-family: 'JetBrains Mono', monospace;
    font-size: 30px;
    font-weight: 700;
    color: #0f172a;
    min-height: 40px;
}

/* Dynamic custom buttons */
div.stButton > button {
    font-family: 'Outfit', sans-serif;
    font-weight: 600;
    font-size: 16px;
    border-radius: 10px;
    height: 50px;
    width: 100%;
    transition: all 0.1s ease;
    border: 1px solid #cbd5e1;
    background-color: #ffffff;
    color: #0f172a;
}

div.stButton > button:hover {
    background-color: #f8fafc;
    border-color: #2563eb;
    color: #2563eb;
}

div.stButton > button:active {
    background-color: #f1f5f9;
}

/* Custom styled divisions for key groups */
.num-btn div.stButton > button {
    background-color: #ffffff;
    border-color: #cbd5e1;
    color: #0f172a;
}
.num-btn div.stButton > button:hover {
    background-color: #f1f5f9;
    border-color: #94a3b8;
    color: #0f172a;
}

.op-btn div.stButton > button {
    background-color: #eff6ff;
    border-color: #bfdbfe;
    color: #1e3a8a;
}
.op-btn div.stButton > button:hover {
    background-color: #dbeafe;
    border-color: #3b82f6;
    color: #1e3a8a;
}

.sci-btn div.stButton > button {
    background-color: #f5f3ff;
    border-color: #ddd6fe;
    color: #6d28d9;
}
.sci-btn div.stButton > button:hover {
    background-color: #ede9fe;
    border-color: #8b5cf6;
    color: #6d28d9;
}

.danger-btn div.stButton > button {
    background-color: #fef2f2;
    border-color: #fecaca;
    color: #b91c1c;
}
.danger-btn div.stButton > button:hover {
    background-color: #fee2e2;
    border-color: #ef4444;
    color: #b91c1c;
}

.equals-btn div.stButton > button {
    background-color: #2563eb;
    border-color: #1d4ed8;
    color: #ffffff;
}
.equals-btn div.stButton > button:hover {
    background-color: #1d4ed8;
    border-color: #1e40af;
    color: #ffffff;
    box-shadow: 0 4px 10px rgba(37, 99, 235, 0.2);
}

/* Matrix layout style */
.matrix-input input {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    color: #0f172a !important;
    font-family: 'JetBrains Mono', monospace !important;
    text-align: center !important;
    border-radius: 8px !important;
}

/* History items styling */
.history-item {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 8px 12px;
    margin-bottom: 8px;
    cursor: pointer;
    transition: all 0.15s ease;
    color: #334155;
}
.history-item:hover {
    background: #f1f5f9;
    border-color: #cbd5e1;
    color: #0f172a;
}

.intern-badge {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 12px;
    margin-top: 20px;
    color: #475569;
}

/* Accent header line */
.accent-line {
    height: 3px;
    background: #2563eb;
    border-radius: 2px;
    margin-bottom: 20px;
}

/* Basic calculator button overrides */
.basic-calc-container div.stButton > button {
    font-size: 26px !important;
    font-weight: 700 !important;
    height: 64px !important;
}

.basic-calc-container .op-btn div.stButton > button {
    color: #1e3a8a !important;
    background-color: #e0f2fe !important;
    border-color: #7dd3fc !important;
}

.basic-calc-container .danger-btn div.stButton > button {
    color: #991b1b !important;
    background-color: #fee2e2 !important;
    border-color: #fca5a5 !important;
}

/* Media Queries for Mobile Responsiveness */
@media (max-width: 768px) {
    div.stButton > button {
        height: 46px !important;
        font-size: 14px !important;
        border-radius: 8px !important;
    }
    .display-box {
        padding: 14px !important;
        min-height: 80px !important;
        margin-bottom: 12px !important;
    }
    .display-expr {
        font-size: 14px !important;
    }
    .display-res {
        font-size: 24px !important;
    }
    .calc-card {
        padding: 16px !important;
        border-radius: 12px !important;
    }
    .basic-calc-container div.stButton > button {
        font-size: 20px !important;
        height: 52px !important;
    }
    html, body, [class*="css"], .stApp {
        font-size: 14px !important;
    }
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

if 'expression' not in st.session_state:
    st.session_state.expression = ""
if 'history' not in st.session_state:
    st.session_state.history = []
if 'last_result' not in st.session_state:
    st.session_state.last_result = ""

def evaluate_expression(expr):
    if not expr:
        return ""
    expr_clean = expr.replace('×', '*').replace('÷', '/')
    expr_clean = expr_clean.replace('^', '**')
    
    replacements = {
        'sin': 'np.sin',
        'cos': 'np.cos',
        'tan': 'np.tan',
        'log': 'np.log10',
        'ln': 'np.log',
        'sqrt': 'np.sqrt',
        'abs': 'np.abs',
        'exp': 'np.exp',
        'π': 'np.pi',
        'e': 'np.e'
    }
    
    eval_str = expr_clean
    for k, v in replacements.items():
        eval_str = re.sub(r'\b' + k + r'\b', v, eval_str)
        eval_str = eval_str.replace(k + '(', v + '(')

    try:
        local_dict = {'np': np}
        result = eval(eval_str, {"__builtins__": None}, local_dict)
        
        if isinstance(result, (int, float, np.number)):
            if np.isnan(result):
                return "Error: Undefined"
            if np.isinf(result):
                return "Error: Infinity"
            if float(result).is_integer():
                formatted = str(int(result))
            else:
                formatted = f"{result:.10g}"
            return formatted
        else:
            return "Error"
    except ZeroDivisionError:
        return "Error: Div by 0"
    except Exception:
        return "Error: Invalid Expression"
def press_key(char):
    st.session_state.expression += str(char)

def clear_display():
    st.session_state.expression = ""
    st.session_state.last_result = ""

def delete_backspace():
    st.session_state.expression = st.session_state.expression[:-1]

def evaluate_and_save():
    expr = st.session_state.expression
    if expr:
        result = evaluate_expression(expr)
        st.session_state.last_result = result
        if not result.startswith("Error"):
        
            history_entry = f"{expr} = {result}"
            if history_entry not in st.session_state.history:
                st.session_state.history.insert(0, history_entry)
               
                if len(st.session_state.history) > 15:
                    st.session_state.history.pop()


def number_to_words(n):
    if n < 0:
        return "minus " + number_to_words(-n)
    
    units = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", 
             "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", 
             "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    
    if n < 20:
        return units[int(n)]
    elif n < 100:
        t = tens[int(n // 10)]
        u = units[int(n % 10)]
        return t + ("-" + u if u != "zero" else "")
    elif n < 1000:
        h = units[int(n // 100)] + " hundred"
        rem = n % 100
        if rem > 0:
            return h + " and " + number_to_words(rem)
        return h
    else:
        return str(n)

def translate_to_words_and_visuals(expr, result):
    if not expr or not result:
        return None, None
        
    expr_clean = expr.replace('×', '*').replace('÷', '/')
    match = re.match(r'^(\d+)\s*([\+\-\*\/])\s*(\d+)$', expr_clean)
    if not match:
        return None, None
        
    left_val = int(match.group(1))
    op = match.group(2)
    right_val = int(match.group(3))
    
    try:
        res_val = float(result)
    except ValueError:
        return None, None
        
    left_word = number_to_words(left_val).capitalize()
    right_word = number_to_words(right_val)
    
    op_word = {
        '+': "plus",
        '-': "minus",
        '*': "times",
        '/': "divided by"
    }.get(op, "")
    
    res_word = "error"
    if not result.startswith("Error"):
        if res_val.is_integer():
            res_word = number_to_words(int(res_val))
        else:
            res_word = f"{res_val:.4g}"
            
    translation = f"📢 **Read aloud:** *{left_word} {op_word} {right_word} equals {res_word}!*"
    
    visuals = ""
    if op == '+':
        emoji = "🍎"
        if left_val <= 20 and right_val <= 20:
            visuals = f"""
            **Let\'s count them!**
            * Left side ({left_val}): {emoji * left_val}
            * Right side ({right_val}): {emoji * right_val}
            * Together they make **{int(res_val)}** Apples!
            * {emoji * int(res_val)}
            """
    elif op == '-':
        emoji = "🎈"
        if left_val <= 20 and right_val <= 20 and res_val >= 0:
            visuals = f"""
            **Let\'s see what happens!**
            * Start with {left_val} Balloons: {emoji * left_val}
            * Take away {right_val} Balloons: {emoji * right_val}
            * You have **{int(res_val)}** Balloons left!
            * {emoji * int(res_val)}
            """
    elif op == '*':
        emoji = "🌟"
        if left_val <= 10 and right_val <= 10:
            grid_lines = "<br>".join([f"{emoji * right_val}" for _ in range(left_val)])
            visuals = f"""
            **Let\'s see the groups!**
            * {left_val} groups of {right_val} stars:
            <div style="font-size: 20px; line-height: 1.5; margin: 10px 0;">{grid_lines}</div>
            * Count them all up to get **{int(res_val)}**!
            """
    elif op == '/':
        emoji = "🍪"
        if left_val <= 20 and right_val > 0 and right_val <= 10 and res_val.is_integer():
            group_size = int(res_val)
            visuals = f"""
            **Let\'s share!**
            * Share {left_val} Cookies among {right_val} friends.
            * Each friend gets **{group_size}** Cookies!
            * {" &nbsp;&nbsp;|&nbsp;&nbsp; ".join([emoji * group_size for _ in range(right_val)])}
            """
            
    return translation, visuals

# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.markdown('<h2 style="margin-top:0px;"><span class="title-gradient">NexCalc</span> Pro</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b; font-size:14px; margin-top:-10px;">Advanced Mathematical Suite</p>', unsafe_allow_html=True)
    
    st.markdown("### Navigation")
    mode = st.radio(
        "Choose Mode:",
        [
            "👶 Basic Calculator",
            "📱 Scientific Calculator", 
            "📊 AI/ML Data Statistics", 
            "🧮 Linear Algebra (Matrices)", 
            "📈 Function Plotter", 
            "🔄 Unit Converter"
        ]
    )
    
    st.markdown("---")
    st.markdown("### Calculation History")
    if st.session_state.history:
        for idx, item in enumerate(st.session_state.history):
            # Clickable history (using button structured like text card)
            parts = item.split(" = ")
            expr_part = parts[0]
            res_part = parts[1]
            
            if st.button(f"{expr_part} \n→ {res_part}", key=f"hist_{idx}"):
                st.session_state.expression = expr_part
                st.session_state.last_result = res_part
                st.rerun()
        if st.button("🗑️ Clear History", key="clear_hist_btn"):
            st.session_state.history = []
            st.rerun()
    else:
        st.markdown('<p style="color:#475569; font-style:italic; font-size:14px;">No calculations yet.</p>', unsafe_allow_html=True)
        
    # Internship Info card
    st.markdown('<div class="intern-badge">', unsafe_allow_html=True)
    st.markdown('<p style="font-weight: 700; color: #0ea5e9; font-size:14px; margin-bottom: 4px;">MIRAI SCHOOL OF TECHNOLOGY</p>', unsafe_allow_html=True)
    st.markdown('<p style="font-size: 13px; font-weight:500; color:#cbd5e1; margin-bottom: 2px;">AI/ML Internship Project</p>', unsafe_allow_html=True)
    st.markdown('<p style="font-size: 12px; color:#64748b; margin-bottom: 0;">Duration: 8 Weeks (Active)</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------- MAIN INTERFACE -----------------

# Page title
st.markdown(f'# <span class="title-gradient">{mode[2:]}</span>', unsafe_allow_html=True)
st.markdown('<div class="accent-line"></div>', unsafe_allow_html=True)

# ----------------- MODE 0: BASIC CALCULATOR -----------------
if mode == "👶 Basic Calculator":
    col_calc, col_info = st.columns([2, 1], gap="large")
    
    with col_calc:
        st.markdown('<div class="calc-card accent-top basic-calc-container" style="border-top-color: #10b981;">', unsafe_allow_html=True)
        st.markdown('<h3 style="color:#10b981; margin-top:0;">Standard Arithmetic</h3>', unsafe_allow_html=True)
        
        # Display Box
        st.markdown('<div class="display-box">', unsafe_allow_html=True)
        st.markdown(f'<div class="display-expr">{st.session_state.expression}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="display-res">{st.session_state.last_result}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Buttons grid
        # Row 1
        r1_c1, r1_c2, r1_c3, r1_c4 = st.columns(4)
        with r1_c1:
            st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
            if st.button("C", key="btn_basic_clear"): clear_display(); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r1_c2:
            st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
            if st.button("DEL", key="btn_basic_del"): delete_backspace(); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r1_c3:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button("÷", key="btn_basic_div"): press_key("÷"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r1_c4:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button("×", key="btn_basic_mul"): press_key("×"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
        # Row 2
        r2_c1, r2_c2, r2_c3, r2_c4 = st.columns(4)
        with r2_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("7", key="btn_basic_7"): press_key("7"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r2_c2:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("8", key="btn_basic_8"): press_key("8"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r2_c3:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("9", key="btn_basic_9"): press_key("9"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r2_c4:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button(r"\-", key="btn_basic_sub"): press_key("-"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
        # Row 3
        r3_c1, r3_c2, r3_c3, r3_c4 = st.columns(4)
        with r3_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("4", key="btn_basic_4"): press_key("4"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r3_c2:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("5", key="btn_basic_5"): press_key("5"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r3_c3:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("6", key="btn_basic_6"): press_key("6"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r3_c4:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button(r"\+", key="btn_basic_add"): press_key("+"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
        # Row 4
        r4_c1, r4_c2, r4_c3, r4_c4 = st.columns(4)
        with r4_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("1", key="btn_basic_1"): press_key("1"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r4_c2:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("2", key="btn_basic_2"): press_key("2"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r4_c3:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("3", key="btn_basic_3"): press_key("3"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r4_c4:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button(".", key="btn_basic_dot"): press_key("."); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
        # Row 5
        r5_c1, r5_c2 = st.columns([2, 2])
        with r5_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("0", key="btn_basic_0"): press_key("0"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r5_c2:
            st.markdown('<div class="equals-btn">', unsafe_allow_html=True)
            if st.button("=", key="btn_basic_equals"): evaluate_and_save(); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_info:
        st.markdown('<div class="calc-card" style="height:100%;">', unsafe_allow_html=True)
        st.markdown("### 🍎 Kid's Math Visualizer")
        
        # Calculate visuals
        expr = st.session_state.expression
        res = st.session_state.last_result
        
        translation, visuals = translate_to_words_and_visuals(expr, res)
        
        if translation:
            st.markdown(translation)
            if visuals:
                st.markdown(visuals, unsafe_allow_html=True)
        else:
            st.info("💡 Try a simple sum like `5 + 3`, `8 - 2`, `4 × 3`, or `12 ÷ 4` to see objects and hear how to read them aloud!")
            
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- MODE 1: SCIENTIFIC CALCULATOR -----------------
elif mode == "📱 Scientific Calculator":
    col_calc, col_info = st.columns([2, 1], gap="large")
    
    with col_calc:
        st.markdown('<div class="calc-card accent-top">', unsafe_allow_html=True)
        
        # Display Box
        st.markdown('<div class="display-box">', unsafe_allow_html=True)
        st.markdown(f'<div class="display-expr">{st.session_state.expression}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="display-res">{st.session_state.last_result}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Grid of buttons (6 rows, 5 columns)
        # Row 1
        r1_c1, r1_c2, r1_c3, r1_c4, r1_c5 = st.columns(5)
        with r1_c1:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("(", key="btn_open_paren"): press_key("("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r1_c2:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button(")", key="btn_close_paren"): press_key(")"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r1_c3:
            st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
            if st.button("C", key="btn_clear"): clear_display(); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r1_c4:
            st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
            if st.button("DEL", key="btn_del"): delete_backspace(); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r1_c5:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button("÷", key="btn_div"): press_key("÷"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
        # Row 2
        r2_c1, r2_c2, r2_c3, r2_c4, r2_c5 = st.columns(5)
        with r2_c1:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("sin", key="btn_sin"): press_key("sin("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r2_c2:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("cos", key="btn_cos"): press_key("cos("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r2_c3:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("tan", key="btn_tan"): press_key("tan("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r2_c4:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("^", key="btn_power"): press_key("^"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r2_c5:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button("×", key="btn_mul"): press_key("×"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        # Row 3
        r3_c1, r3_c2, r3_c3, r3_c4, r3_c5 = st.columns(5)
        with r3_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("7", key="btn_7"): press_key("7"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r3_c2:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("8", key="btn_8"): press_key("8"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r3_c3:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("9", key="btn_9"): press_key("9"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r3_c4:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("ln", key="btn_ln"): press_key("ln("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r3_c5:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button(r"\-", key="btn_sub"): press_key("-"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        # Row 4
        r4_c1, r4_c2, r4_c3, r4_c4, r4_c5 = st.columns(5)
        with r4_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("4", key="btn_4"): press_key("4"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r4_c2:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("5", key="btn_5"): press_key("5"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r4_c3:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("6", key="btn_6"): press_key("6"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r4_c4:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("log", key="btn_log"): press_key("log("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r4_c5:
            st.markdown('<div class="op-btn">', unsafe_allow_html=True)
            if st.button(r"\+", key="btn_add"): press_key("+"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        # Row 5
        r5_c1, r5_c2, r5_c3, r5_c4, r5_c5 = st.columns(5)
        with r5_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("1", key="btn_1"): press_key("1"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r5_c2:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("2", key="btn_2"): press_key("2"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r5_c3:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("3", key="btn_3"): press_key("3"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r5_c4:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("√", key="btn_sqrt"): press_key("sqrt("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r5_c5:
            st.markdown('<div class="equals-btn">', unsafe_allow_html=True)
            if st.button("=", key="btn_equals"): evaluate_and_save(); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        # Row 6
        r6_c1, r6_c2, r6_c3, r6_c4, r6_c5 = st.columns(5)
        with r6_c1:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button("0", key="btn_0"): press_key("0"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r6_c2:
            st.markdown('<div class="num-btn">', unsafe_allow_html=True)
            if st.button(".", key="btn_dot"): press_key("."); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r6_c3:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("π", key="btn_pi"): press_key("π"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r6_c4:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("e", key="btn_e"): press_key("e"); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with r6_c5:
            st.markdown('<div class="sci-btn">', unsafe_allow_html=True)
            if st.button("abs", key="btn_abs"): press_key("abs("); st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_info:
        st.markdown('<div class="calc-card" style="height:100%;">', unsafe_allow_html=True)
        st.markdown("### 💡 Quick Guide")
        st.write(r"""
        * **Order of Operations**: NexCalc evaluates math syntax mathematically (PEMDAS).
        * **Trigonometry**: Trigonometric functions like `sin(x)`, `cos(x)`, and `tan(x)` take inputs in **radians**.
        * **Logarithms**: `ln` computes base-\(e\) (natural log), while `log` computes base-10.
        * **Constants**: You can directly multiply by mathematical constants. For example, `5×π` or `3×e`.
        * **Memory retrieval**: Double-click any item in the history sidebar to quickly load it back into the calculator display.
        """)
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- MODE 2: AI/ML DATA STATISTICS -----------------
elif mode == "📊 AI/ML Data Statistics":
    st.markdown('<div class="calc-card accent-top">', unsafe_allow_html=True)
    st.markdown("### Data Analyzer & Probability Density Visualizer")
    st.write("Input sample data values to calculate central tendencies, variance metrics, and plot normal distributions.")
    
    data_input = st.text_input(
        "Enter data values (separated by commas):",
        value="14.2, 18.5, 15.6, 20.4, 22.8, 17.1, 15.6, 19.3, 21.0, 16.5, 18.5, 23.4, 15.6"
    )
    
    try:
        # Parse data safely
        data_list = [float(x.strip()) for x in data_input.split(",") if x.strip()]
        
        if len(data_list) < 2:
            st.warning("⚠️ Please enter at least 2 numeric values to compute statistical dispersion.")
        else:
            # Stats Calculations
            data_arr = np.array(data_list)
            mean_val = np.mean(data_arr)
            median_val = np.median(data_arr)
            min_val = np.min(data_arr)
            max_val = np.max(data_arr)
            range_val = max_val - min_val
            variance_val = np.var(data_arr, ddof=1) # sample variance
            std_val = np.std(data_arr, ddof=1) # sample std dev
            
            # Compute Mode
            vals, counts = np.unique(data_arr, return_counts=True)
            mode_indices = np.argwhere(counts == np.max(counts))
            modes = vals[mode_indices].flatten()
            if len(modes) == len(data_arr):
                mode_str = "No repeating values (No Mode)"
            else:
                mode_str = ", ".join([f"{x:.4g}" for x in modes])
            
            # Displays
            s_col1, s_col2, s_col3, s_col4 = st.columns(4)
            with s_col1:
                st.metric("Mean (μ)", f"{mean_val:.5g}")
                st.metric("Median (Median)", f"{median_val:.5g}")
            with s_col2:
                st.metric("Variance (σ²)", f"{variance_val:.5g}")
                st.metric("Std Dev (σ)", f"{std_val:.5g}")
            with s_col3:
                st.metric("Minimum", f"{min_val:.5g}")
                st.metric("Maximum", f"{max_val:.5g}")
            with s_col4:
                st.metric("Range", f"{range_val:.5g}")
                st.metric("Mode(s)", mode_str)
                
            # Plotly Charts
            st.markdown("---")
            chart_col1, chart_col2 = st.columns(2)
            
            with chart_col1:
                st.markdown("#### Histogram & Distribution curve")
                # Build histogram
                fig_hist = px.histogram(
                    x=data_list, 
                    nbins=12,
                    labels={'x': 'Value'},
                    title="Data Frequency Histogram",
                    color_discrete_sequence=['#0ea5e9']
                )
                fig_hist.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font_color='#334155',
                    xaxis=dict(gridcolor='#e2e8f0'),
                    yaxis=dict(gridcolor='#e2e8f0'),
                    bargap=0.08
                )
                st.plotly_chart(fig_hist, use_container_width=True)
                
            with chart_col2:
                st.markdown("#### Box Plot & Outlier Detection")
                fig_box = px.box(
                    y=data_list,
                    labels={'y': 'Value'},
                    title="Interquartile Range Box & Whiskers",
                    color_discrete_sequence=['#10b981']
                )
                fig_box.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font_color='#334155',
                    yaxis=dict(gridcolor='#e2e8f0')
                )
                st.plotly_chart(fig_box, use_container_width=True)
                
    except ValueError:
        st.error("Error: Please make sure all values in the input list are valid integers or decimals.")
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------- MODE 3: LINEAR ALGEBRA -----------------
elif mode == "🧮 Linear Algebra (Matrices)":
    st.markdown('<div class="calc-card accent-top">', unsafe_allow_html=True)
    st.markdown("### Matrix Calculator & Spectral Solver")
    
    m_dim = st.radio("Select Matrix Dimension:", [2, 3], horizontal=True)
    
    st.markdown("#### Input Matrix A Elements")
    
    # Grid input layout for Matrix A
    mat_a = np.zeros((m_dim, m_dim))
    
    # Streamlit column wrappers for Matrix element entry
    mat_cols = st.columns(m_dim)
    for r in range(m_dim):
        for c in range(m_dim):
            with mat_cols[c]:
                # Unique key, input field styled via st.number_input
                val = st.number_input(
                    f"A[{r+1},{c+1}]", 
                    value=1.0 if r==c else 0.0, 
                    key=f"A_{r}_{c}",
                    step=0.5
                )
                mat_a[r, c] = val
                
    st.markdown("---")
    st.markdown("#### Choose Operation to Perform")
    op_la = st.selectbox(
        "Select Operation:",
        ["Calculate Determinant", "Transpose Matrix", "Trace of Matrix", "Calculate Inverse", "Eigenvalues & Eigenvectors"]
    )
    
    # Calculate button
    if st.button("Solve Matrix A", key="btn_solve_matrix"):
        st.markdown("#### Results")
        try:
            if op_la == "Calculate Determinant":
                det = np.linalg.det(mat_a)
                st.info(f"**Determinant of Matrix A (det(A))** = `{det:.6g}`")
                
            elif op_la == "Transpose Matrix":
                transposed = mat_a.T
                st.write("**Transpose (Aᵀ)**:")
                st.dataframe(pd.DataFrame(transposed))
                
            elif op_la == "Trace of Matrix":
                trace_val = np.trace(mat_a)
                st.info(f"**Trace of Matrix A (tr(A))** = `{trace_val:.6g}`")
                
            elif op_la == "Calculate Inverse":
                det = np.linalg.det(mat_a)
                if abs(det) < 1e-12:
                    st.error("⚠️ Determinant is zero (singular matrix). The inverse matrix does not exist.")
                else:
                    inv_mat = np.linalg.inv(mat_a)
                    st.write("**Inverse Matrix (A⁻¹)**:")
                    st.dataframe(pd.DataFrame(inv_mat))
                    
            elif op_la == "Eigenvalues & Eigenvectors":
                eigenvals, eigenvecs = np.linalg.eig(mat_a)
                st.write("**Eigenvalues (λ)**:")
                for i, val in enumerate(eigenvals):
                    st.write(f"- λ{i+1}: `{val:.6g}`")
                st.write("**Corresponding Eigenvectors (Normalized)**:")
                st.dataframe(pd.DataFrame(eigenvecs, columns=[f"v{i+1}" for i in range(len(eigenvals))]))
                
        except Exception as e:
            st.error(f"Error in matrix operation: {str(e)}")
            
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------- MODE 4: FUNCTION PLOTTER -----------------
elif mode == "📈 Function Plotter":
    st.markdown('<div class="calc-card accent-top">', unsafe_allow_html=True)
    st.markdown("### Interactive Math Plotter & Numerical Gradient")
    st.write("Write standard Python formulas to plot graphs in real-time. Use `x` as your variable.")
    
    # Multi-line column layout
    p_col1, p_col2 = st.columns([1, 2], gap="large")
    
    with p_col1:
        st.markdown("#### Settings")
        func_expr = st.text_input("Enter Function f(x):", value="sin(x) * x")
        
        # Ranges
        x_min = st.slider("X Minimum range:", -50.0, -1.0, -10.0, step=1.0)
        x_max = st.slider("X Maximum range:", 1.0, 50.0, 10.0, step=1.0)
        steps = st.slider("Number of points:", 100, 1000, 400, step=50)
        
        st.markdown("#### Tangent Line Calculator")
        tangent_point = st.slider("Tangent point (x₀):", float(x_min), float(x_max), 0.0, step=0.5)
        
    with p_col2:
        # Pre-process formula safely
        # Replace functions to numpy expressions
        clean_func = func_expr.replace('^', '**')
        # Allowed names mapping
        allowed = {
            'sin': np.sin,
            'cos': np.cos,
            'tan': np.tan,
            'log': np.log10,
            'ln': np.log,
            'sqrt': np.sqrt,
            'exp': np.exp,
            'pi': np.pi,
            'e': np.e,
            'abs': np.abs
        }
        
        try:
            x_vals = np.linspace(x_min, x_max, steps)
            # Evaluate safely for arrays
            y_vals = []
            for xv in x_vals:
                res = eval(clean_func, {"__builtins__": None}, {**allowed, 'x': xv})
                y_vals.append(res)
            
            y_vals = np.array(y_vals, dtype=float)
            
            # Compute tangent numerical derivative (finite differences)
            h = 1e-5
            y0 = eval(clean_func, {"__builtins__": None}, {**allowed, 'x': tangent_point})
            y0_h = eval(clean_func, {"__builtins__": None}, {**allowed, 'x': tangent_point + h})
            slope = (y0_h - y0) / h
            
            # Calculate tangent line equation: y = slope*(x - x0) + y0
            tangent_vals = slope * (x_vals - tangent_point) + y0
            
            # Build Plotly Plot
            fig_plot = go.Figure()
            
            # main curve
            fig_plot.add_trace(go.Scatter(
                x=x_vals, y=y_vals,
                mode='lines',
                name=f'f(x) = {func_expr}',
                line=dict(color='#0ea5e9', width=3)
            ))
            
            # tangent line
            fig_plot.add_trace(go.Scatter(
                x=x_vals, y=tangent_vals,
                mode='lines',
                name=f"Tangent at x={tangent_point}",
                line=dict(color='#f43f5e', width=2, dash='dash')
            ))
            
            # tangent point indicator
            fig_plot.add_trace(go.Scatter(
                x=[tangent_point], y=[y0],
                mode='markers',
                name='Point (x₀, y₀)',
                marker=dict(color='#f43f5e', size=10, symbol='circle')
            ))
            
            fig_plot.update_layout(
                title=f"Plot of f(x) and Derivative Tangent (Slope: {slope:.4g})",
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color='#334155',
                xaxis=dict(gridcolor='#e2e8f0', zeroline=True, zerolinecolor='#cbd5e1'),
                yaxis=dict(gridcolor='#e2e8f0', zeroline=True, zerolinecolor='#cbd5e1'),
                legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
            )
            
            st.plotly_chart(fig_plot, use_container_width=True)
            
        except Exception as e:
            st.error(f"⚠️ Syntax Error in function. Please review formula formatting. (Error: {str(e)})")
            st.write("Examples of valid expressions: `sin(x) * x`, `x**2 - 3*x + 1`, `abs(x) * cos(x)`")
            
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------- MODE 5: UNIT CONVERTER -----------------
else:
    st.markdown('<div class="calc-card accent-top">', unsafe_allow_html=True)
    st.markdown("### Smart Unit Conversion Dashboard")
    
    u_col1, u_col2 = st.columns(2)
    
    with u_col1:
        category = st.selectbox(
            "Select Conversion Category:",
            ["Length", "Mass/Weight", "Temperature", "Digital Storage"]
        )
        val_to_convert = st.number_input("Enter Value:", value=1.0, step=0.1)
        
    with u_col2:
        if category == "Length":
            units = {
                "Millimeters (mm)": 0.001,
                "Centimeters (cm)": 0.01,
                "Meters (m)": 1.0,
                "Kilometers (km)": 1000.0,
                "Inches (in)": 0.0254,
                "Feet (ft)": 0.3048,
                "Yards (yd)": 0.9144,
                "Miles (mi)": 1609.344
            }
            from_unit = st.selectbox("Convert From:", list(units.keys()))
            to_unit = st.selectbox("Convert To:", list(units.keys()))
            
            # calculate
            m_val = val_to_convert * units[from_unit]
            res_val = m_val / units[to_unit]
            
        elif category == "Mass/Weight":
            units = {
                "Grams (g)": 0.001,
                "Kilograms (kg)": 1.0,
                "Pounds (lb)": 0.45359237,
                "Ounces (oz)": 0.028349523,
                "Stones (st)": 6.35029318
            }
            from_unit = st.selectbox("Convert From:", list(units.keys()))
            to_unit = st.selectbox("Convert To:", list(units.keys()))
            
            # calculate
            kg_val = val_to_convert * units[from_unit]
            res_val = kg_val / units[to_unit]
            
        elif category == "Temperature":
            from_unit = st.selectbox("Convert From:", ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"])
            to_unit = st.selectbox("Convert To:", ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"])
            
            # calculate
            # Convert to Kelvin first
            if from_unit == "Celsius (°C)":
                k_val = val_to_convert + 273.15
            elif from_unit == "Fahrenheit (°F)":
                k_val = (val_to_convert - 32) * 5/9 + 273.15
            else:
                k_val = val_to_convert
                
            # Convert Kelvin to output
            if to_unit == "Celsius (°C)":
                res_val = k_val - 273.15
            elif to_unit == "Fahrenheit (°F)":
                res_val = (k_val - 273.15) * 9/5 + 32
            else:
                res_val = k_val
                
        else: # Digital Storage
            units = {
                "Bytes (B)": 1,
                "Kilobytes (KB)": 1024,
                "Megabytes (MB)": 1024**2,
                "Gigabytes (GB)": 1024**3,
                "Terabytes (TB)": 1024**4,
                "Petabytes (PB)": 1024**5
            }
            from_unit = st.selectbox("Convert From:", list(units.keys()))
            to_unit = st.selectbox("Convert To:", list(units.keys()))
            
            # calculate
            bytes_val = val_to_convert * units[from_unit]
            res_val = bytes_val / units[to_unit]
            
        st.markdown(f"#### Output Result:")
        st.info(f"👉 **{val_to_convert} {from_unit.split(' (')[0]}** = `{res_val:.6g}` **{to_unit.split(' (')[0]}**")
        
    st.markdown('</div>', unsafe_allow_html=True)
