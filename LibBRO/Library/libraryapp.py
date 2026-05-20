"""
LibraryPro - Library Management System
A modern web-based library management application built with Streamlit.
Features: Book management, Member registration, Borrowing tracking, Return processing
"""

import streamlit as st
from datetime import date
import pandas as pd

import librarymanagement as db
import auth

# ═══════════════════════════════════════════════════════════════════
#  PAGE CONFIGURATION
# ═══════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="LibraryPro",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database and session
db.initialize_db()
auth.init_session()

# ═══════════════════════════════════════════════════════════════════
#  STYLING & CSS
# ═══════════════════════════════════════════════════════════════════
APP_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

* { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif !important; }

.stApp, [data-testid="stAppViewContainer"] { background: #fdf6ee !important; }
[data-testid="stHeader"], [data-testid="stToolbar"], footer, #MainMenu { display: none !important; }

[data-testid="stSidebarCollapseButton"], [data-testid="collapsedControl"], button[kind="header"] { display: none !important; }
section[data-testid="stSidebar"][aria-expanded="false"] { width: 240px !important; transform: none !important; display: block !important; }

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #7c3209 0%, #9a4510 40%, #b56018 75%, #c47820 100%) !important;
    border-right: none !important;
    box-shadow: 4px 0 24px rgba(80,25,0,0.30) !important;
    min-width: 240px !important; max-width: 240px !important; width: 240px !important;
}
[data-testid="stSidebar"] > div:first-child { padding: 0 !important; }
[data-testid="stSidebarContent"] { background: transparent !important; padding: 0 !important; }

[data-testid="stSidebar"] .stButton > button {
    background: transparent !important;
    border: none !important;
    color: rgba(255,240,210,0.80) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.93rem !important;
    font-weight: 500 !important;
    text-align: left !important;
    width: 100% !important;
    padding: 0.68rem 1.1rem !important;
    border-radius: 10px !important;
    margin: 1px 0 !important;
    box-shadow: none !important;
    transition: all 0.18s ease !important;
    white-space: nowrap !important;
    line-height: 1.4 !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(255,255,255,0.12) !important;
    color: #fff !important;
    transform: none !important;
    box-shadow: none !important;
}

[data-testid="stSidebar"] .nav-active > .stButton > button {
    background: rgba(255,240,200,0.18) !important;
    box-shadow: inset 3px 0 0 rgba(255,235,180,0.85) !important;
    color: #fff !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] .signout-btn > .stButton > button {
    background: rgba(255,255,255,0.10) !important;
    border: 1px solid rgba(255,240,200,0.25) !important;
    color: rgba(255,240,210,0.85) !important;
    font-size: 0.86rem !important;
    font-weight: 500 !important;
    padding: 0.55rem 1.1rem !important;
    border-radius: 10px !important;
    width: calc(100% - 1.6rem) !important;
    margin: 0 0.8rem 1rem !important;
    white-space: nowrap !important;
    display: flex !important;
    align-items: center !important;
    transition: all 0.18s ease !important;
}
[data-testid="stSidebar"] .signout-btn > .stButton > button:hover {
    background: rgba(255,255,255,0.20) !important;
    color: #fff !important;
}

.main .block-container { padding: 1.8rem 2.2rem 2rem !important; max-width: 100% !important; }

.page-header { display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 1.8rem; }
.page-title { font-size: 1.80rem; font-weight: 800; color: #2d1200; line-height: 1.15; }
.page-sub { font-size: 0.85rem; color: #a07050; margin-top: 3px; font-weight: 400; }

.stat-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.1rem; margin-bottom: 1.8rem; }
.stat-card {
    background: #fff; border-radius: 16px; padding: 1.4rem 1.5rem;
    box-shadow: 0 1px 4px rgba(120,60,0,0.08), 0 4px 16px rgba(120,60,0,0.05);
    display: flex; align-items: center; gap: 1rem;
    transition: all 0.3s ease;
    animation: cardSlide 0.5s cubic-bezier(0.16,1,0.3,1) both;
    border: 1px solid #f5e8d8;
}
.stat-card:hover { transform: translateY(-3px); box-shadow: 0 8px 28px rgba(120,60,0,0.12); }
@keyframes cardSlide { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
.stat-icon { width: 52px; height: 52px; border-radius: 14px; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; flex-shrink: 0; }
.icon-brown { background: #fff3e0; }
.icon-amber { background: #fff8e1; }
.icon-rust { background: #fbe9e7; }
.icon-sage { background: #f1f8e9; }
.stat-num { font-size: 1.75rem; font-weight: 800; color: #2d1200; line-height: 1; }
.stat-lbl { font-size: 0.78rem; color: #a07050; font-weight: 500; margin-top: 3px; text-transform: uppercase; letter-spacing: 0.5px; }

.white-panel { background: #fff; border-radius: 18px; box-shadow: 0 1px 4px rgba(120,60,0,0.07), 0 4px 16px rgba(120,60,0,0.04); padding: 1.5rem 1.8rem; margin-bottom: 1.4rem; border: 1px solid #f5e8d8; }
.panel-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 1.2rem; padding-bottom: 0.8rem; border-bottom: 1px solid #fdf0e0; }
.panel-title { font-size: 1.0rem; font-weight: 700; color: #2d1200; }

.stTabs [data-baseweb="tab-list"] { background: #fdf6ee !important; border-radius: 10px !important; padding: 4px !important; gap: 2px !important; border: 1px solid #f0dcc8 !important; margin-bottom: 1.2rem !important; }
.stTabs [data-baseweb="tab"] { color: #7c4a1e !important; font-weight: 600 !important; border-radius: 7px !important; padding: 8px 20px !important; font-size: 0.88rem !important; transition: all 0.18s !important; background: transparent !important; }
.stTabs [data-baseweb="tab"]:hover { background: #f0dcc8 !important; color: #3d1a00 !important; }
.stTabs [aria-selected="true"] { background: linear-gradient(135deg, #b45309, #92400e) !important; color: #fff !important; box-shadow: 0 2px 8px rgba(180,83,9,0.30) !important; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none !important; }

[data-testid="stDataFrame"] > div { border-radius: 12px !important; overflow: hidden !important; border: 1px solid #f0dcc8 !important; }

.stTextInput > label, .stNumberInput > label, .stSelectbox > label { font-size: 0.73rem !important; font-weight: 600 !important; color: #6b3a1f !important; text-transform: uppercase !important; letter-spacing: 0.5px !important; margin-bottom: 4px !important; }
.stTextInput > div > div > input, .stNumberInput > div > div > input { background: #fdf6ee !important; border: 1.5px solid #f0dcc8 !important; border-radius: 9px !important; color: #2d1200 !important; font-size: 0.92rem !important; box-shadow: none !important; transition: all 0.2s ease !important; }
.stTextInput > div > div > input:focus, .stNumberInput > div > div > input:focus { border-color: #b45309 !important; background: #fff !important; box-shadow: 0 0 0 3px rgba(180,83,9,0.10) !important; outline: none !important; }

div[data-baseweb="select"] > div { background: #fdf6ee !important; border: 1.5px solid #f0dcc8 !important; border-radius: 9px !important; font-size: 0.92rem !important; color: #2d1200 !important; }
div[data-baseweb="select"] > div:focus-within { border-color: #b45309 !important; box-shadow: 0 0 0 3px rgba(180,83,9,0.10) !important; }

.stFormSubmitButton > button, .stButton > button { background: linear-gradient(135deg, #b45309 0%, #92400e 100%) !important; color: #fff !important; border: none !important; border-radius: 9px !important; font-size: 0.86rem !important; font-weight: 600 !important; padding: 0.65rem 1.4rem !important; box-shadow: 0 4px 14px rgba(180,83,9,0.28) !important; transition: all 0.2s ease !important; }
.stFormSubmitButton > button:hover, .stButton > button:hover { background: linear-gradient(135deg, #92400e 0%, #78350f 100%) !important; transform: translateY(-2px) !important; box-shadow: 0 8px 20px rgba(180,83,9,0.38) !important; }

[data-testid="stForm"] { background: #fdf6ee !important; border: 1px solid #f0dcc8 !important; border-radius: 14px !important; padding: 1.2rem 1.4rem !important; }

.badge { display: inline-flex; align-items: center; gap: 5px; padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; }
.badge-brown { background: #fff3e0; color: #92400e; }
.badge-amber { background: #fff8e1; color: #b45309; }

.section-label { font-size: 0.78rem; font-weight: 700; color: #b45309; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.8rem; display: flex; align-items: center; gap: 6px; }

::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #fdf6ee; }
::-webkit-scrollbar-thumb { background: #d4a574; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #b45309; }
</style>
"""

SIDEBAR_CSS = """
<style>
.sb-logo { padding: 2rem 1.4rem 1.4rem; border-bottom: 1px solid rgba(255,240,200,0.18); margin-bottom: 1rem; }
.sb-logo-icon { font-size: 2.2rem; margin-bottom: 0.3rem; }
.sb-logo-name { font-size: 1.30rem; font-weight: 800; color: #fff; letter-spacing: -0.3px; }
.sb-logo-tag { font-size: 0.72rem; color: rgba(255,240,210,0.55); font-weight: 400; margin-top: 1px; }
.sb-section { font-size: 0.68rem; font-weight: 700; text-transform: uppercase; letter-spacing: 1.2px; color: rgba(255,240,200,0.45); padding: 0 1.4rem; margin: 0 0 0.5rem; }
.sb-user { padding: 0.8rem 1.4rem 1rem; border-bottom: 1px solid rgba(255,240,200,0.15); margin-bottom: 0.8rem; display: flex; align-items: center; gap: 10px; }
.sb-avatar { width: 34px; height: 34px; border-radius: 50%; background: rgba(255,240,200,0.20); display: flex; align-items: center; justify-content: center; font-size: 0.9rem; flex-shrink: 0; }
.sb-user-name { font-size: 0.85rem; font-weight: 600; color: #fff; }
.sb-user-role { font-size: 0.72rem; color: rgba(255,240,210,0.55); }
</style>
"""


# ═══════════════════════════════════════════════════════════════════
#  SIDEBAR RENDERING
# ═══════════════════════════════════════════════════════════════════
def render_sidebar() -> None:
    """Render the navigation sidebar with menu items and user info."""
    st.markdown(SIDEBAR_CSS, unsafe_allow_html=True)

    if "page" not in st.session_state:
        st.session_state.page = "Dashboard"

    current = st.session_state.page

    nav_items = [
        ("🏠  Dashboard", "Dashboard"),
        ("📚  Books", "Books"),
        ("👤  Members", "Members"),
        ("🔄  Transactions", "Transactions"),
    ]

    with st.sidebar:
        # Logo and branding
        st.markdown("""
        <div class="sb-logo">
            <div class="sb-logo-icon">📚</div>
            <div class="sb-logo-name">LibraryPro</div>
            <div class="sb-logo-tag">Management System</div>
        </div>
        """, unsafe_allow_html=True)

        # User information section
        st.markdown(f"""
        <div class="sb-user">
            <div class="sb-avatar">👤</div>
            <div>
                <div class="sb-user-name">{st.session_state.get('username', 'Admin')}</div>
                <div class="sb-user-role">Administrator</div>
            </div>
        </div>
        <div class="sb-section">Main Menu</div>
        """, unsafe_allow_html=True)

        # Navigation menu buttons
        for label, key in nav_items:
            is_active = current == key
            if is_active:
                st.markdown('<div class="nav-active">', unsafe_allow_html=True)
            if st.button(label, key=f"nav_{key}", use_container_width=True):
                st.session_state.page = key
                st.rerun()
            if is_active:
                st.markdown('</div>', unsafe_allow_html=True)

        # Sign out button
        st.markdown('<div style="height: 1rem"></div>', unsafe_allow_html=True)
        st.markdown('<div class="signout-btn">', unsafe_allow_html=True)
        if st.button("🚪  Sign Out", key="nav_logout", use_container_width=True):
            auth.logout()
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════
#  DASHBOARD PAGE
# ═══════════════════════════════════════════════════════════════════
def render_dashboard() -> None:
    """Render the main dashboard with key statistics and recent activity."""
    total_books, total_members, borrowed, returned = db.get_stats()

    # Page header
    st.markdown("""
    <div class="page-header">
        <div>
            <div class="page-title">Dashboard</div>
            <div class="page-sub">Overview of your library system</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Statistics cards with animations
    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card" style="animation-delay: 0.05s">
            <div class="stat-icon icon-brown">📚</div>
            <div><div class="stat-num">{total_books}</div><div class="stat-lbl">Total Books</div></div>
        </div>
        <div class="stat-card" style="animation-delay: 0.12s">
            <div class="stat-icon icon-amber">👤</div>
            <div><div class="stat-num">{total_members}</div><div class="stat-lbl">Members</div></div>
        </div>
        <div class="stat-card" style="animation-delay: 0.19s">
            <div class="stat-icon icon-rust">📤</div>
            <div><div class="stat-num">{borrowed}</div><div class="stat-lbl">Borrowed</div></div>
        </div>
        <div class="stat-card" style="animation-delay: 0.26s">
            <div class="stat-icon icon-sage">✅</div>
            <div><div class="stat-num">{returned}</div><div class="stat-lbl">Returned</div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Recent activity section
    st.markdown(
        """<div class="white-panel"><div class="panel-header"><div class="panel-title">📊 Recent Borrowing Activity</div></div>""",
        unsafe_allow_html=True
    )
    records = db.get_all_borrowings()
    page_size = 10
    total_records = len(records)
    total_pages = (total_records + page_size - 1) // page_size if total_records else 1
    page = st.session_state.get("dashboard_page", 1)
    page = max(1, min(page, total_pages))
    st.session_state["dashboard_page"] = page

    if records:
        start = (page - 1) * page_size
        page_records = records[start:start + page_size]
        st.dataframe(pd.DataFrame(page_records), use_container_width=True, hide_index=True)

        if total_pages > 1:
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("← Previous", key="dashboard_prev") and page > 1:
                    st.session_state.dashboard_page = page - 1
            with col2:
                st.markdown(f"**Page {page} of {total_pages}**")
            with col3:
                if st.button("Next →", key="dashboard_next") and page < total_pages:
                    st.session_state.dashboard_page = page + 1
    else:
        st.info("📭 No borrowing records yet.")
    st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════
#  BOOKS PAGE
# ═══════════════════════════════════════════════════════════════════
def render_books() -> None:
    """Render the books management page."""
    books = db.get_all_books()
    genre_options = [
        "Romance",
        "Fantasy",
        "Thrillers/Suspense",
        "Mystery",
        "Science Fiction",
        "Young Adult (YA)",
        "Historical Fiction",
        "Horror",
        "Contemporary Fiction",
        "Biography/Memoir",
    ]
    
    st.markdown(f"""
    <div class="page-header">
        <div><div class="page-title">Books</div><div class="page-sub">Manage your book collection</div></div>
        <div class="badge badge-brown">📚 {len(books)} total</div>
    </div>""", unsafe_allow_html=True)

    # Display all books
    st.markdown(
        """<div class="white-panel"><div class="panel-header"><div class="panel-title">📖 All Books</div></div>""",
        unsafe_allow_html=True
    )
    if books:
        st.dataframe(pd.DataFrame(books), use_container_width=True, hide_index=True)
    else:
        st.info("📭 No books in the library yet.")
    st.markdown("</div>", unsafe_allow_html=True)

    # Tabs for book operations
    tab1, tab2, tab3 = st.tabs(["➕ Add Book", "✏️ Edit Book", "🗑️ Delete Book"])
    
    with tab1:
        st.markdown('<div class="section-label">📖 Add New Book</div>', unsafe_allow_html=True)
        with st.form("add_book_form"):
            c1, c2 = st.columns(2)
            with c1:
                title = st.text_input("Title")
                author = st.text_input("Author")
            with c2:
                genre = st.selectbox("Genre", genre_options)
                quantity = st.number_input("Quantity", min_value=1, value=1)
            
            if st.form_submit_button("Add Book", use_container_width=True):
                if title and author:
                    ok, msg = db.add_book(title, author, genre, quantity)
                    if ok:
                        st.success(f"✅ '{title}' added successfully!")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
                else:
                    st.warning("⚠️ Title and Author are required.")

    with tab2:
        if books:
            opts = {f"[#{b['book_id']}] {b['title']}": b for b in books}
            selected_book = opts[st.selectbox("Select Book", list(opts.keys()))]
            
            with st.form("update_book_form"):
                c1, c2 = st.columns(2)
                with c1:
                    new_title = st.text_input("Title", value=selected_book["title"])
                    new_author = st.text_input("Author", value=selected_book["author"])
                with c2:
                    current_genre = selected_book["genre"] or genre_options[0]
                    genre_select_options = [current_genre] + [g for g in genre_options if g != current_genre]
                    new_genre = st.selectbox("Genre", genre_select_options, index=0)
                    new_quantity = st.number_input("Quantity", min_value=0, value=selected_book["quantity"])
                
                if st.form_submit_button("Save Changes", use_container_width=True):
                    ok, msg = db.update_book(selected_book["book_id"], new_title, new_author, new_genre, new_quantity)
                    if ok:
                        st.success("✅ Book updated successfully!")
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
        else:
            st.info("No books available to edit.")

    with tab3:
        if books:
            opts = {f"[#{b['book_id']}] {b['title']}": b["book_id"] for b in books}
            selected_id = opts[st.selectbox("Select Book to Delete", list(opts.keys()))]
            
            if st.button("🗑️ Confirm Delete", key="del_book_btn", use_container_width=True):
                ok, msg = db.delete_book(selected_id)
                if ok:
                    st.success(f"✅ {msg}")
                    st.rerun()
                else:
                    st.error(f"❌ {msg}")
        else:
            st.info("No books available to delete.")


# ═══════════════════════════════════════════════════════════════════
#  MEMBERS PAGE
# ═══════════════════════════════════════════════════════════════════
def render_members() -> None:
    """Render the members management page."""
    members = db.get_all_members()
    
    st.markdown(f"""
    <div class="page-header">
        <div><div class="page-title">Members</div><div class="page-sub">Manage registered library members</div></div>
        <div class="badge badge-brown">👤 {len(members)} total</div>
    </div>""", unsafe_allow_html=True)

    # Display all members
    st.markdown(
        """<div class="white-panel"><div class="panel-header"><div class="panel-title">👥 All Members</div></div>""",
        unsafe_allow_html=True
    )
    if members:
        st.dataframe(pd.DataFrame(members), use_container_width=True, hide_index=True)
    else:
        st.info("📭 No members registered yet.")
    st.markdown("</div>", unsafe_allow_html=True)

    # Tabs for member operations
    tab1, tab2, tab3 = st.tabs(["➕ Add Member", "✏️ Edit Member", "🗑️ Delete Member"])
    
    with tab1:
        st.markdown('<div class="section-label">👤 Register New Member</div>', unsafe_allow_html=True)
        with st.form("add_member_form"):
            c1, c2 = st.columns(2)
            with c1:
                name = st.text_input("Full Name")
            with c2:
                email = st.text_input("Email Address")
            
            if st.form_submit_button("Register Member", use_container_width=True):
                if name and email:
                    ok, msg = db.add_member(name, email)
                    if ok:
                        st.success(f"✅ '{name}' registered successfully!")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
                else:
                    st.warning("⚠️ All fields are required.")

    with tab2:
        if members:
            opts = {f"[#{m['member_id']}] {m['name']}": m for m in members}
            selected_member = opts[st.selectbox("Select Member", list(opts.keys()))]
            
            with st.form("update_member_form"):
                c1, c2 = st.columns(2)
                with c1:
                    new_name = st.text_input("Full Name", value=selected_member["name"])
                with c2:
                    new_email = st.text_input("Email", value=selected_member["email"])
                
                if st.form_submit_button("Save Changes", use_container_width=True):
                    ok, msg = db.update_member(selected_member["member_id"], new_name, new_email)
                    if ok:
                        st.success("✅ Member updated successfully!")
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
        else:
            st.info("No members available to edit.")

    with tab3:
        if members:
            opts = {f"[#{m['member_id']}] {m['name']}": m["member_id"] for m in members}
            selected_id = opts[st.selectbox("Select Member to Delete", list(opts.keys()))]
            
            if st.button("🗑️ Confirm Delete", key="del_mem_btn", use_container_width=True):
                ok, msg = db.delete_member(selected_id)
                if ok:
                    st.success(f"✅ {msg}")
                    st.rerun()
                else:
                    st.error(f"❌ {msg}")
        else:
            st.info("No members available to delete.")


# ═══════════════════════════════════════════════════════════════════
#  TRANSACTIONS PAGE
# ═══════════════════════════════════════════════════════════════════
def render_transactions() -> None:
    """Render the borrowing transactions management page."""
    records = db.get_all_borrowings()
    
    st.markdown(f"""
    <div class="page-header">
        <div><div class="page-title">Transactions</div><div class="page-sub">Track book borrowings and returns</div></div>
        <div class="badge badge-amber">🔄 {len(records)} records</div>
    </div>""", unsafe_allow_html=True)

    # Display all transactions
    st.markdown(
        """<div class="white-panel"><div class="panel-header"><div class="panel-title">📋 All Borrowing Records</div></div>""",
        unsafe_allow_html=True
    )
    page_size = 10
    total_records = len(records)
    total_pages = (total_records + page_size - 1) // page_size if total_records else 1
    page = st.session_state.get("transactions_page", 1)
    page = max(1, min(page, total_pages))
    st.session_state["transactions_page"] = page

    if records:
        start = (page - 1) * page_size
        page_records = records[start:start + page_size]
        st.dataframe(pd.DataFrame(page_records), use_container_width=True, hide_index=True)

        if total_pages > 1:
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("← Previous", key="transactions_prev") and page > 1:
                    st.session_state.transactions_page = page - 1
            with col2:
                st.markdown(f"**Page {page} of {total_pages}**")
            with col3:
                if st.button("Next →", key="transactions_next") and page < total_pages:
                    st.session_state.transactions_page = page + 1
    else:
        st.info("📭 No borrowing records yet.")
    st.markdown("</div>", unsafe_allow_html=True)

    # Borrowing and return operations
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown('<div class="section-label">📤 Borrow a Book</div>', unsafe_allow_html=True)
        books = db.get_available_books()
        members = db.get_members_ordered()
        
        if books and members:
            with st.form("borrow_form"):
                book_opts = {f"[{b['book_id']}] {b['title']} (qty: {b['quantity']})": b["book_id"] for b in books}
                member_opts = {f"[{m['member_id']}] {m['name']}": m["member_id"] for m in members}
                
                selected_book = st.selectbox("Book", list(book_opts.keys()))
                selected_member = st.selectbox("Member", list(member_opts.keys()))
                
                if st.form_submit_button("📤 Borrow Book", use_container_width=True):
                    ok, msg = db.borrow_book(book_opts[selected_book], member_opts[selected_member])
                    if ok:
                        st.success(f"✅ {msg}")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
        else:
            st.warning("⚠️ Need available books and registered members to proceed.")

    with c2:
        st.markdown('<div class="section-label">📥 Return a Book</div>', unsafe_allow_html=True)
        active = db.get_active_borrowings()
        
        if active:
            with st.form("return_form"):
                return_opts = {f"[#{r['borrow_id']}] {r['title']} — {r['name']}": r["borrow_id"] for r in active}
                selected_return = st.selectbox("Active Borrowing", list(return_opts.keys()))
                
                if st.form_submit_button("📥 Return Book", use_container_width=True):
                    ok, msg = db.return_book(return_opts[selected_return])
                    if ok:
                        st.success(f"✅ {msg}")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
        else:
            st.info("📭 No active borrowings to return.")


# ═══════════════════════════════════════════════════════════════════
#  MAIN APPLICATION
# ═══════════════════════════════════════════════════════════════════
def show_app() -> None:
    """Display the main application interface."""
    st.markdown(APP_CSS, unsafe_allow_html=True)
    render_sidebar()
    
    page = st.session_state.get("page", "Dashboard")
    
    if page == "Dashboard":
        render_dashboard()
    elif page == "Books":
        render_books()
    elif page == "Members":
        render_members()
    elif page == "Transactions":
        render_transactions()


# ═══════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════════
if auth.is_logged_in():
    show_app()
else:
    auth.show_login_page()
