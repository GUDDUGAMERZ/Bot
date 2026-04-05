import streamlit as st
import sympy as sp
import re

st.set_page_config(page_title="Integral Bot - Premium", page_icon="📐", layout="centered")

# Premium Dark Theme
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
}
.stTextInput > div > div > input {
    background-color: #1e1e2f;
    color: white;
    border-radius: 30px;
    font-size: 16px;
    border: 1px solid #6c63ff;
}
[data-testid="stHeader"] {
    background-color: rgba(0,0,0,0);
}
h1, h2, h3, p {
    color: white !important;
}
.stChatMessage {
    background-color: #1e1e2f !important;
    border-radius: 15px !important;
}
div[data-testid="stChatMessage"] {
    background-color: #1e1e2f;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("🧮 Integral Calculus Chatbot")
st.caption("✨ Premium Edition | Indefinite + Definite + All Methods ✨")

# Sidebar - Methods Info
with st.sidebar:
    st.markdown("## 📚 Supported Methods")
    st.markdown("""
    - ✅ Substitution Method
    - ✅ Integration by Parts
    - ✅ Partial Fractions
    - ✅ Trigonometric Transformation
    - ✅ Definite Integration
    - ✅ Area Under Curve
    - ✅ Volume by Integration
    """)
    st.markdown("---")
    st.markdown("### 📝 Example Questions:")
    st.code("""
1. x**2
2. sin(x)
3. 1/(x**2-1)
4. x*exp(x)
5. ∫ x**2 dx from 0 to 2
    """)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

def extract_math_expression(text):
    """Extract math expression from natural language question"""
    text = text.lower()
    
    # Pattern 1: Direct ∫ symbol
    match = re.search(r'∫\s*([^d∫]+?)(?:\s*d[xt]|\s*$)', text)
    if match:
        return match.group(1).strip()
    
    # Pattern 2: "integrate x^2"
    match = re.search(r'integrate\s+(.+?)(?:\s+dx|\s*$)', text)
    if match:
        return match.group(1).strip()
    
    # Pattern 3: Direct expression
    match = re.search(r'([\d\w\^\(\)\+\-\*\/\s]+?)(?:\s*dx|\s*$)', text)
    if match:
        return match.group(1).strip()
    
    return text.strip()

def extract_limits(question):
    """Extract upper and lower limits for definite integration"""
    # Pattern: from a to b or between a and b or limits a to b
    match = re.search(r'(?:from|between)\s+(\d+)\s+(?:to|and)\s+(\d+)', question.lower())
    if match:
        return float(match.group(1)), float(match.group(2))
    
    # Pattern: ∫ x^2 dx from 0 to 2
    match = re.search(r'from\s+(\d+)\s+to\s+(\d+)', question.lower())
    if match:
        return float(match.group(1)), float(match.group(2))
    
    return None, None

def solve_integral(question):
    x = sp.Symbol('x')
    
    try:
        # Check for definite integration
        lower, upper = extract_limits(question)
        
        if lower is not None and upper is not None:
            expr_str = extract_math_expression(question)
            expr = sp.sympify(expr_str)
            result = sp.integrate(expr, (x, lower, upper))
            return f"∫({expr_str}) dx from {lower} to {upper} = {sp.latex(result)}"
        
        # Indefinite integration
        expr_str = extract_math_expression(question)
        expr = sp.sympify(expr_str)
        result = sp.integrate(expr, x)
        
        return f"∫ {expr_str} dx = {sp.latex(result)} + C"
        
    except sp.SympifyError:
        return "⚠️ Invalid math expression. Examples: x**2, sin(x), 1/(x**2-1), x*exp(x)"
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

# User input
user_input = st.chat_input("Type your integration question here...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Get answer
    with st.spinner("Solving..."):
        answer = solve_integral(user_input)
    
    # Add assistant message
    with st.chat_message("assistant"):
        st.markdown(answer)
    
    st.session_state.messages.append({"role": "assistant", "content": answer})
