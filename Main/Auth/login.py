# Main/Auth/login.py
import sqlite3, hashlib, secrets, datetime
from pathlib import Path
from urllib.parse import unquote
import streamlit as st

st.set_page_config(page_title="Login • Rowdy SkillSync", layout="centered")

# ---------- SQLite (self-contained) ----------
DB_PATH = Path(__file__).parent / "users.db"

def _conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    with _conn() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

def _hash(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

def create_user(username: str, password: str):
    u = (username or "").strip()
    p = (password or "").strip()
    if not u or not p:
        return False, "Username and password are required."
    salt = secrets.token_hex(16)
    h = _hash(p, salt)
    try:
        with _conn() as con:
            con.execute(
                "INSERT INTO users (username, salt, password_hash, created_at) VALUES (?,?,?,?)",
                (u, salt, h, datetime.datetime.utcnow().isoformat())
            )
        return True, None
    except sqlite3.IntegrityError:
        return False, "Username already exists."

def verify_user(username: str, password: str) -> bool:
    u = (username or "").strip()
    p = (password or "").strip()
    if not u or not p:
        return False
    with _conn() as con:
        row = con.execute("SELECT salt, password_hash FROM users WHERE username = ?", (u,)).fetchone()
    if not row:
        return False
    salt, stored = row
    return _hash(p, salt) == stored

# ---------- Boot ----------
init_db()
# seed demo accounts if table empty
with _conn() as con:
    count = con.execute("SELECT COUNT(*) FROM users").fetchone()[0]
if count == 0:
    create_user("danny", "1234")
    create_user("admin", "password")

# ---------- Return URL ----------
# Works on old & new Streamlit
try:
    qs = st.query_params
    return_url = unquote(qs.get("return", ["http://localhost:8503"])[0])
except Exception:
    qs = st.experimental_get_query_params()
    return_url = unquote(qs.get("return", ["http://localhost:8503"])[0])

# ---------- UI ----------
st.title("Sign in to Rowdy SkillSync")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Log in")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")
    if st.button("Log in"):
        if verify_user(u, p):
            st.success(f"Welcome, {u}! Redirecting…")
            # Best-effort redirect (works reliably)
            st.markdown(f'<meta http-equiv="refresh" content="0; url={return_url}?u={u}">', unsafe_allow_html=True)
            st.stop()
        else:
            st.error("Invalid username or password.")

with col2:
    st.subheader("Create account")
    nu = st.text_input("New username")
    np = st.text_input("New password", type="password")
    if st.button("Create account"):
        ok, err = create_user(nu, np)
        if ok:
            st.success("Account created. You can now log in.")
        else:
            st.error(err or "Could not create account.")
