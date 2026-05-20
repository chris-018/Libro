import streamlit as st

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


def init_session():
    for k, v in [("logged_in", False), ("login_error", ""), ("username", "")]:
        if k not in st.session_state:
            st.session_state[k] = v


def login(username, password):
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        st.session_state.logged_in   = True
        st.session_state.username    = username
        st.session_state.login_error = ""
        return True
    st.session_state.login_error = "Invalid username or password."
    return False


def logout():
    st.session_state.logged_in   = False
    st.session_state.username    = ""
    st.session_state.login_error = ""


def is_logged_in():
    return st.session_state.get("logged_in", False)


BOOKS_SVG = """
<svg viewBox="0 0 300 290" xmlns="http://www.w3.org/2000/svg"
     style="width:260px;height:260px;display:block;margin:auto;">
  <text x="230" y="48"  font-size="16" fill="#6ec6d4" opacity="0.8">&#10022;</text>
  <text x="42"  y="82"  font-size="12" fill="#6ec6d4" opacity="0.65">&#10022;</text>
  <text x="258" y="118" font-size="9"  fill="#6ec6d4" opacity="0.55">&#10022;</text>
  <text x="58"  y="148" font-size="9"  fill="#6ec6d4" opacity="0.45">&#10022;</text>
  <ellipse cx="58"  cy="200" rx="15" ry="28" fill="#4CAF50" opacity="0.48" transform="rotate(-30 58 200)"/>
  <ellipse cx="44"  cy="216" rx="12" ry="22" fill="#388E3C" opacity="0.42" transform="rotate(-50 44 216)"/>
  <rect   x="240" y="238" width="26" height="20" rx="4" fill="#c07850"/>
  <rect   x="238" y="234" width="30" height="7"  rx="3" fill="#a0622a"/>
  <ellipse cx="253" cy="222" rx="14" ry="20" fill="#4CAF50" opacity="0.58" transform="rotate(10 253 222)"/>
  <ellipse cx="264" cy="218" rx="11" ry="16" fill="#388E3C" opacity="0.48" transform="rotate(25 264 218)"/>
  <ellipse cx="152" cy="265" rx="88" ry="11" fill="rgba(0,0,0,0.08)"/>
  <rect x="72"  y="234" width="168" height="26" rx="4" fill="#e07070"/>
  <rect x="72"  y="234" width="16"  height="26" rx="4" fill="#c05050"/>
  <rect x="88"  y="236" width="150" height="22" fill="#f9e8e8" rx="2"/>
  <rect x="80"  y="204" width="158" height="32" rx="4" fill="#e8b840"/>
  <rect x="80"  y="204" width="18"  height="32" rx="4" fill="#c89820"/>
  <rect x="98"  y="206" width="138" height="28" fill="#fef3cc" rx="2"/>
  <rect x="178" y="200" width="9"   height="24" rx="2" fill="#e07070"/>
  <polygon points="178,222 187,222 182,230" fill="#e07070"/>
  <rect x="88"  y="174" width="142" height="32" rx="4" fill="#2d5f6b"/>
  <rect x="88"  y="174" width="16"  height="32" rx="4" fill="#1a3f4a"/>
  <rect x="104" y="176" width="124" height="28" fill="#e8f4f8" rx="2"/>
  <circle cx="170" cy="190" r="9"  fill="none" stroke="#e8b840" stroke-width="1.8"/>
  <circle cx="170" cy="190" r="4"  fill="#e8b840" opacity="0.5"/>
  <rect x="96"  y="144" width="136" height="32" rx="4" fill="#4a7c59"/>
  <rect x="96"  y="144" width="15"  height="32" rx="4" fill="#2d5a3a"/>
  <rect x="111" y="146" width="119" height="28" fill="#e8f5ec" rx="2"/>
  <rect x="102" y="108" width="130" height="38" rx="5" fill="#2c3e6b"/>
  <rect x="102" y="108" width="17"  height="38" rx="5" fill="#1a2a50"/>
  <rect x="119" y="110" width="111" height="34" fill="#e8eaf6" rx="2"/>
  <polygon points="170,118 180,126 170,134 160,126" fill="none" stroke="#e8b840" stroke-width="1.4"/>
  <polygon points="170,122 176,126 170,130 164,126" fill="#e8b840" opacity="0.4"/>
  <g transform="rotate(-8 80 266)">
    <rect    x="80"  y="263" width="120" height="6" rx="3" fill="#2d2d2d"/>
    <polygon points="80,266 70,263 80,260" fill="#d4a020"/>
    <rect    x="196" y="263" width="9"   height="6" rx="1" fill="#888"/>
  </g>
</svg>
"""

LOGIN_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Lora:wght@400;500&family=DM+Sans:wght@300;400;500;600;700&display=swap');

* { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif !important; }

/* ── page bg ── */
.stApp, [data-testid="stAppViewContainer"] {
    background: #fdf6ee !important;
    min-height: 100vh !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stSidebar"], [data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"], footer, #MainMenu {
    display: none !important;
}

/* ── block container: centered card layout ── */
[data-testid="stAppViewContainer"] > .main > .block-container {
    padding: 2rem 1rem !important;
    max-width: 1080px !important;
    min-height: 100vh !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: center !important;
    align-items: center !important;
}

.login-card {
    width: 100%;
    max-width: 920px;
    background: #ffffff;
    border-radius: 32px;
    overflow: hidden;
    box-shadow: 0 30px 70px rgba(64,76,99,0.08);
}

/* ── kill all gaps in vertical stacks ── */
[data-testid="stVerticalBlock"] { gap: 0 !important; }
[data-testid="stVerticalBlock"] > div { margin-bottom: 0 !important; }

/* ══ NAVBAR — top of card ══ */
.lb-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 1rem 2rem;
    background: transparent;
    border-radius: 0;
    border-bottom: 1px solid rgba(84, 82, 78, 0.08);
}
.lb-logo { font-size: 1.15rem; font-weight: 500; color: #1d1d1d; letter-spacing: -0.2px; }
.lb-logo b { font-weight: 700; color: #b04f2e; }
.lb-nav-right { display:flex; align-items:center; gap:12px; font-size:0.82rem; color:#7b7b7b; }
.lb-signup {
    background: #1c2e1c; color: #fff; border: none;
    border-radius: 10px; padding: 9px 20px;
    font-size:0.85rem; font-weight: 600;
    cursor: pointer; font-family:'DM Sans',sans-serif;
}

/* ══ CARD BODY: the horizontal block of 2 columns ══ */
[data-testid="stHorizontalBlock"] {
    gap: 0 !important;
    background: transparent !important;
    border-radius: 0 !important;
    overflow: hidden !important;
    box-shadow: none !important;
    align-items: stretch !important;
    min-height: 440px !important;
}
/* remove column internal padding */
[data-testid="stHorizontalBlock"] > [data-testid="column"] {
    padding: 0 !important;
}
[data-testid="stHorizontalBlock"] > [data-testid="column"] > div,
[data-testid="stHorizontalBlock"] > [data-testid="column"] > div > div {
    padding: 0 !important;
    gap: 0 !important;
}

/* ── LEFT panel wrapper ── */
.lb-left {
    padding: 3rem 3rem 2.5rem;
    background: transparent;
}
.lb-title {
    font-family: 'Lora', serif !important;
    font-size: 2.1rem !important;
    font-weight: 400 !important;
    color: #1c1c1c !important;
    margin-bottom: 1.5rem !important;
    letter-spacing: -0.35px !important;
    display: block;
}

/* ── RIGHT panel wrapper ── */
.lb-right {
    background: transparent;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 2.3rem;
    min-height: 440px;
}

/* ── forgot, social, hint ── */
.lb-forgot { font-size:0.79rem; color:#888; text-align:center; margin-top:0.55rem; cursor:pointer; display:block; }
.lb-social  { display:flex; align-items:center; gap:8px; margin-top:1.2rem; font-size:0.78rem; color:#888; }
.lb-sicon   {
    width:30px; height:30px; border-radius:50%;
    background:#fff; border:1px solid #ddd;
    display:inline-flex; align-items:center; justify-content:center;
    font-size:0.74rem; font-weight:700; color:#444; cursor:pointer;
}
.lb-hint {
    background:#fef9f0; border:1px solid #fde8c0; border-radius:8px;
    padding:8px 12px; font-size:0.76rem; color:#92400e;
    text-align:center; margin-top:0.85rem; line-height:1.5;
}
.lb-error {
    background:#fef2f2; border:1px solid #fecaca; border-radius:8px;
    padding:7px 12px; font-size:0.78rem; color:#b91c1c; margin-top:0.5rem;
}

/* ══ INPUTS ══ */
.stTextInput > label {
    font-family:'DM Sans',sans-serif !important;
    font-size:0.80rem !important; font-weight:500 !important;
    color:#3a3a3a !important; text-transform:none !important;
    letter-spacing:0 !important; margin-bottom:4px !important;
}
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.96) !important;
    border: 1px solid rgba(212, 209, 201, 0.95) !important;
    border-radius: 12px !important; color:#1f1f1f !important;
    font-family:'DM Sans',sans-serif !important;
    font-size:0.95rem !important; padding:0.95rem 1rem !important;
    box-shadow:none !important; transition: all 0.18s ease !important;
}
.stTextInput > div > div > input::placeholder { color:#b0ada7 !important; font-size:0.92rem !important; }
.stTextInput > div > div > input:focus {
    border-color: rgba(28,46,28,0.7) !important; background:#fff !important;
    box-shadow:0 0 0 4px rgba(28,46,28,0.08) !important; outline:none !important;
}
.stTextInput > div > div { border:none !important; background:transparent !important; box-shadow:none !important; }

/* ══ LOG IN BUTTON ══ */
.stFormSubmitButton > button {
    background:#1c2e1c !important; color:#fff !important;
    border:none !important; border-radius:12px !important;
    font-family:'DM Sans',sans-serif !important;
    font-size:0.96rem !important; font-weight:700 !important;
    padding:0.9rem 1rem !important; width:100% !important;
    margin-top:1.2rem !important; box-shadow:0 10px 24px rgba(28,46,28,0.18) !important;
    letter-spacing:0.15px !important; transition:all 0.2s ease !important;
}
.stFormSubmitButton > button:hover { background:#2f5331 !important; transform:none !important; }
[data-testid="stForm"] { background:transparent !important; border:none !important; padding:0 !important; }

/* shadow on navbar to tie it visually to the card body */
.nav-wrap {
    box-shadow: none;
    border-radius: 0;
}
</style>
"""


def show_login_page():
    st.markdown(LOGIN_CSS, unsafe_allow_html=True)

    # ── Outer: narrow margins, centre the card ──
    _, centre, _ = st.columns([1, 6, 1])

    with centre:
        st.markdown('<div class="login-card"><div class="login-card-inner">', unsafe_allow_html=True)

        # ── NAVBAR — same width as columns below ──
        st.markdown(
            '<div class="nav-wrap">'
            '<div class="lb-nav">'
            '<div class="lb-logo">Libra<b>Pro</b></div>'
            '<div class="lb-nav-right">'
            "Don't have an account?&nbsp;"
            '<button class="lb-signup">Sign Up</button>'
            '</div>'
            '</div>'
            '</div>',
            unsafe_allow_html=True
        )

        # ── BODY: left form + right illustration ──
        left_col, right_col = st.columns([1, 1])

        # ── LEFT: form ──
        with left_col:
            st.markdown('<div class="lb-left">', unsafe_allow_html=True)
            st.markdown('<span class="lb-title">Log in</span>', unsafe_allow_html=True)

            with st.form("login_form", clear_on_submit=False):
                st.text_input("Username or Email",
                              placeholder="Enter your username or email address", key="u")
                st.markdown("<div style='height:0.1rem'></div>", unsafe_allow_html=True)
                st.text_input("Password", type="password",
                              placeholder="Enter your password", key="p")
                submitted = st.form_submit_button("Log In", use_container_width=True)
                if submitted:
                    if login(st.session_state.get("u", ""),
                             st.session_state.get("p", "")):
                        st.rerun()

            st.markdown('<span class="lb-forgot">Forgot Password?</span>',
                        unsafe_allow_html=True)

            if st.session_state.login_error:
                st.markdown(
                    f'<div class="lb-error">&#10060; {st.session_state.login_error}</div>',
                    unsafe_allow_html=True)

            st.markdown(
                '<div class="lb-social">Log In with&nbsp;'
                '<span class="lb-sicon">G</span>'
                '<span class="lb-sicon">f</span>'
                '<span class="lb-sicon">&#128247;</span>'
                '<span class="lb-sicon">in</span>'
                '</div>',
                unsafe_allow_html=True)

            st.markdown(
                '<div class="lb-hint">'
                '&#128273; Username: <strong>admin</strong>'
                '&nbsp;|&nbsp;Password: <strong>admin123</strong>'
                '</div>',
                unsafe_allow_html=True)

            st.markdown('</div>', unsafe_allow_html=True)

        # ── RIGHT: illustration ──
        with right_col:
            st.markdown(
                '<div class="lb-right">' + BOOKS_SVG + '</div>',
                unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)