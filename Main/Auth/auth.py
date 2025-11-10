import sqlite3, hashlib, secrets, datetime
from pathlib import Path
import streamlit as st

# --- Database setup ---
DB_PATH = Path(__file__).parent / "users.db"

def _conn():
    return sqlite3.connect(DB_PATH)

def _hash(password: str, salt: str) -> str:
    """Create a SHA256 hash of password + salt."""
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

def init_db():
    """Initialize database and create demo users if empty."""
    with _conn() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS user (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
    # Add demo users if empty
    with _conn() as con:
        cur = con.execute("SELECT COUNT(*) FROM user")
        if cur.fetchone()[0] == 0:
            create_user("danny", "1234")
            create_user("admin", "password")

def create_user(username: str, password: str) -> tuple[bool, str | None]:
    """Register a new user."""
    username = username.strip()
    if not username or not password:
        return False, "Username and password required."

    salt = secrets.token_hex(16)
    h = _hash(password, salt)

    try:
        with _conn() as con:
            con.execute(
                "INSERT INTO user (username, salt, password_hash, created_at) VALUES (?, ?, ?, ?)",
                (username, salt, h, datetime.datetime.utcnow().isoformat())
            )
        return True, None
    except sqlite3.IntegrityError:
        return False, "Username already exists."

def verify_user(username: str, password: str) -> bool:
    """Check if username + password are valid."""
    with _conn() as con:
        row = con.execute(
            "SELECT salt, password_hash FROM user WHERE username = ?",
            (username.strip(),)
        ).fetchone()
    if not row:
        return False

    salt, stored = row
    return _hash(password, salt) == stored

def require_login():
    """Require user to be logged in for protected pages."""
    if st.session_state.get("user"):
        with st.sidebar:
            st.caption(f"Signed in as **{st.session_state['user']}**")
            if st.button("Log out"):
                st.session_state.clear()
                st.switch_page("Auth/login.py")
        return True

    st.switch_page("Auth/login.py")
    st.stop()
