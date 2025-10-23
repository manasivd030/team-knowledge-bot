import streamlit as st
import sqlite3, datetime as dt, re, math
from collections import Counter, defaultdict

st.set_page_config(page_title="KB Chatbot", layout="wide")
st.title("🤖 Simple KB Chatbot")

# ---------------------------- DB ----------------------------
def db():
    conn = sqlite3.connect("knowledge.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            created_at TEXT
        )
    """)
    return conn

def add_note(title, content):
    with db() as conn:
        conn.execute(
            "INSERT INTO notes(title, content, created_at) VALUES(?,?,?)",
            (title, content, dt.datetime.now().strftime("%Y-%m-%d %H:%M"))
        )
        conn.commit()

def delete_note(note_id: int):
    with db() as conn:
        conn.execute("DELETE FROM notes WHERE id=?", (note_id,))
        conn.commit()

def get_notes():
    with db() as conn:
        return conn.execute("SELECT id, title, content FROM notes ORDER BY id DESC").fetchall()

# ------------------------- Tiny TF-IDF -------------------------
def tokenize(text: str):
    return re.findall(r"[a-z0-9]+", text.lower())

def build_idf(texts):
    """Return idf dict for corpus."""
    N = len(texts) or 1
    df = Counter()
    for t in texts:
        df.update(set(tokenize(t)))
    idf = {w: math.log((N + 1) / (df[w] + 1)) + 1.0 for w in df}
    return idf

def tfidf_vector(text, idf):
    tf = Counter(tokenize(text))
    vec = {}
    for w, cnt in tf.items():
        if w in idf:
            vec[w] = (cnt / max(len(tf), 1)) * idf[w]
    return vec

def cosine(v1, v2):
    if not v1 or not v2: return 0.0
    keys = set(v1) | set(v2)
    num = sum(v1.get(k,0)*v2.get(k,0) for k in keys)
    d1 = math.sqrt(sum(v*v for v in v1.values()))
    d2 = math.sqrt(sum(v*v for v in v2.values()))
    return num / (d1*d2 + 1e-9)

def best_sentence(query, content, idf):
    sentences = re.split(r"(?<=[.!?])\s+", content.strip())
    if not sentences: return content[:400], 0.0
    qv = tfidf_vector(query, idf)
    best, score = "", -1
    for s in sentences:
        sv = tfidf_vector(s, idf)
        sc = cosine(qv, sv)
        if sc > score:
            best, score = s, sc
    return best, score

def highlight(text, query):
    qwords = set(tokenize(query))
    def repl(m):
        word = m.group(0)
        return f"**{word}**" if word.lower() in qwords else word
    return re.sub(r"[A-Za-z0-9]+", repl, text)

# ---------------------------- UI ----------------------------
tab_chat, tab_kb = st.tabs(["💬 Chat", "📚 Knowledge"])

with tab_chat:
    st.subheader("Ask your knowledge buddy")
    q = st.text_input("Your question", placeholder="e.g., How do we set Enabled on EmployeeActivated?")
    if st.button("Ask") and q.strip():
        notes = get_notes()
        if not notes:
            st.warning("KB is empty. Add some notes in the Knowledge tab.")
        else:
            # Build corpus idf from note contents
            idf = build_idf([n[2] for n in notes])

            # Rank notes by TF-IDF cosine to the whole note (title + content)
            qv = tfidf_vector(q, idf)
            scored = []
            for nid, title, content in notes:
                docv = tfidf_vector((title or "") + " " + (content or ""), idf)
                scored.append((cosine(qv, docv), nid, title, content))
            scored.sort(reverse=True, key=lambda x: x[0])

            top_score, nid, title, content = scored[0]
            sent, sscore = best_sentence(q, content, idf)

            st.markdown("### Answer")
            if sscore <= 0:
                st.write("I couldn't find an exact match. Try adding more details to the KB.")
            else:
                st.write(highlight(sent, q))
                st.caption(f"Source: **{title}**  ·  Note ID: {nid}  ·  Score: {sscore:.3f}")

with tab_kb:
    st.subheader("Add a KB note")
    c1, c2 = st.columns([3,1])
    with c1:
        title = st.text_input("Title", placeholder="Onboarding flow / Employee lifecycle")
    content = st.text_area("Content", height=160, placeholder="Describe steps, rules, edge cases, owners…")
    with c2:
        if st.button("Save", use_container_width=True):
            if title.strip() and content.strip():
                add_note(title.strip(), content.strip())
                st.success("Saved!")
                st.rerun()
            else:
                st.warning("Please provide both title and content.")

    st.divider()
    st.subheader("KB Notes")
    rows = get_notes()
    if not rows:
        st.info("No notes yet.")
    else:
        for nid, t, c in rows:
            with st.expander(f"🗒️ {t}"):
                st.write(c)
                if st.button("Delete", key=f"del-{nid}"):
                    delete_note(nid)
                    st.success("Deleted.")
                    st.rerun()

st.caption("Tip: the bot only answers from your saved notes. Add more KB to improve answers.")
