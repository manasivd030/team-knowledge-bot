import streamlit as st
import sqlite3
import datetime as dt

# --- App title ---
st.title("💬 Team Knowledge Base")

# --- Database setup ---
def get_db():
    conn = sqlite3.connect("knowledge.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            created_at TEXT
        )
    """)
    return conn

# --- Delete note ---
def delete_note(note_id):
    conn = get_db()
    conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()
    st.success(f"🗑️ Note {note_id} deleted successfully!")
    st.rerun()  # <— replace experimental_rerun with rerun

# --- Add new note ---
st.subheader("Add a new note")
title = st.text_input("Title")
content = st.text_area("Content", height=150)

if st.button("Save Note"):
    if title and content:
        conn = get_db()
        conn.execute(
            "INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)",
            (title, content, dt.datetime.now().strftime("%Y-%m-%d %H:%M"))
        )
        conn.commit()
        conn.close()
        st.success("✅ Note saved successfully!")
        st.rerun()
    else:
        st.warning("Please fill in both title and content.")

# --- Show saved notes ---
st.subheader("Saved Notes")
conn = get_db()
rows = conn.execute("SELECT id, title, content, created_at FROM notes ORDER BY id DESC").fetchall()
conn.close()

if rows:
    for row in rows:
        col1, col2 = st.columns([5, 1])
        with col1:
            st.markdown(f"### 🗒️ {row[1]}")
            st.write(row[2])
            st.caption(f"Added on {row[3]}")
        with col2:
            if st.button("Delete", key=f"del_{row[0]}", use_container_width=True):
                delete_note(row[0])
        st.divider()
else:
    st.info("No notes yet — add one above!")
