import requests
import streamlit as st

BASE_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Agentic Ops Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Agentic Ops Assistant")

# -------------------------
# SESSION STATE
# -------------------------

if "token" not in st.session_state:
    st.session_state.token = None

if "session_id" not in st.session_state:
    st.session_state.session_id = "demo-session"

# -------------------------
# LOGIN
# -------------------------

st.sidebar.header("🔐 Login")

username = st.sidebar.text_input("Username")
password = st.sidebar.text_input(
    "Password",
    type="password"
)

if st.sidebar.button("Login"):

    response = requests.post(
        f"{BASE_URL}/login",
        json={
            "username": username,
            "password": password
        }
    )

    if response.status_code == 200:

        token = response.json()["access_token"]

        st.session_state.token = token

        st.sidebar.success(
            "Login Successful"
        )

    else:
        st.sidebar.error(
            "Invalid Credentials"
        )

# -------------------------
# SHOW TOKEN
# -------------------------

if st.session_state.token:

    st.sidebar.success(
        "Authenticated"
    )

# -------------------------
# CHAT SECTION
# -------------------------

st.header("💬 Chat")

session_id = st.text_input(
    "Session ID",
    value=st.session_state.session_id
)

message = st.text_input(
    "Message",
    placeholder="ticket TCK-1001"
)

if st.button("Send"):

    if not st.session_state.token:
        st.error(
            "Please login first"
        )

    else:

        response = requests.post(
            f"{BASE_URL}/chat",
            headers={
                "Authorization":
                    f"Bearer {st.session_state.token}"
            },
            json={
                "session_id": session_id,
                "message": message
            }
        )

        st.subheader("Response")

        st.json(
            response.json()
        )

# -------------------------
# APPROVAL SECTION
# -------------------------

st.divider()

st.header("✅ Approval Center")

approval_session = st.text_input(
    "Approval Session ID"
)

col1, col2 = st.columns(2)

with col1:

    if st.button("Approve"):

        response = requests.post(
            f"{BASE_URL}/approve",
            headers={
                "Authorization":
                    f"Bearer {st.session_state.token}"
            },
            json={
                "session_id":
                    approval_session,
                "approved": True
            }
        )

        st.json(
            response.json()
        )

with col2:

    if st.button("Reject"):

        response = requests.post(
            f"{BASE_URL}/approve",
            headers={
                "Authorization":
                    f"Bearer {st.session_state.token}"
            },
            json={
                "session_id":
                    approval_session,
                "approved": False
            }
        )

        st.json(
            response.json()
        )

# -------------------------
# STATUS SECTION
# -------------------------

st.divider()

st.header("📊 Session Status")

status_session = st.text_input(
    "Status Session ID"
)

if st.button(
    "Get Status"
):

    response = requests.get(
        f"{BASE_URL}/status/{status_session}",
        headers={
            "Authorization":
                f"Bearer {st.session_state.token}"
        }
    )

    st.json(
        response.json()
    )

# -------------------------
# DEMO QUERIES
# -------------------------

st.divider()

st.header("🚀 Demo Queries")

st.code(
"""
ticket TCK-1001

server web-prod-01

refund ORD-5001

refund ORD-5003

What is FastAPI?
"""
)