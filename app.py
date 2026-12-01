
import streamlit as st
from pathlib import Path

from database import create_tables
from seed_data import seed_database

from views import (
    dashboard,
    employees,
    brands,
    pods,
    availability,
    roster_view,
    conflicts,
    edit_roster
)


# Application logo
BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "logo.png"

logo_exists = LOGO_PATH.exists()


# Page configuration
st.set_page_config(
    page_title="Smart Roster Management",
    page_icon=str(LOGO_PATH),
    layout="wide",
    initial_sidebar_state="expanded"
)


# Database initialization
@st.cache_resource
def initialize_database():

    create_tables()
    seed_database()

    return True


# Application loading screen
if not st.session_state.get("app_initialized", False):

    loading_screen = st.empty()

    with loading_screen.container():

        left, center, right = st.columns([1, 2, 1])

        with center:

            if logo_exists:
                st.image(str(LOGO_PATH), width=120)

            st.subheader("Smart Roster Management")

            with st.spinner("Initializing application..."):
                initialize_database()

    st.session_state["app_initialized"] = True

    loading_screen.empty()

else:
    initialize_database()


# Sidebar branding
if logo_exists:
    st.sidebar.image(str(LOGO_PATH), width=85)

st.sidebar.title("Smart Roster")

st.sidebar.caption("Workforce Management System")

st.sidebar.divider()


# Application navigation
pages = {
    "Dashboard": dashboard.show,
    "Employees": employees.show,
    "Brands & Processes": brands.show,
    "Pods & Teams": pods.show,
    "Leave & Holidays": availability.show,
    "Generate Roster": roster_view.show,
    "Edit Roster": edit_roster.show,
    "Conflict Reports": conflicts.show
}


selected_page = st.sidebar.radio(
    "Navigation",
    list(pages.keys())
)


st.sidebar.divider()

st.sidebar.caption("Smart Roster Management v1.0")


# Display selected page
pages[selected_page]()
