import os
import re, json, sqlite3
from pathlib import Path

import streamlit as st
import pandas as pd
import google.generativeai as genai
import PyPDF2
from docx import Document  # from python-docx

# -------------------- Page header --------------------
st.title("Rowdy Skillsync - Job Recommender")
st.write("Enter your resume or questions below to generate responses and find jobs catered to your skillset!")

# -------------------- API key (move off code!) --------------------
# Put your key in .streamlit/secrets.toml as:
# GEMINI_API_KEY = "your_real_key_here"
API_KEY = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")
if not API_KEY:
    st.warning("No API key found. Add GEMINI_API_KEY to .streamlit/secrets.toml or your env.")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

# -------------------- SQLite (resume store) --------------------
DB_PATH = Path(__file__).resolve().parents[1] / "jobs.db"  # …/Main/jobs.db
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS resumes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  filename TEXT,
  filetype TEXT,
  content TEXT
)
""")
conn.commit()

# -------------------- Resume upload & parse --------------------
uploaded_file = st.file_uploader("Upload Resume", type=["txt", "pdf", "docx"])
if uploaded_file:
    filename = uploaded_file.name
    filetype = uploaded_file.type

    content = ""
    if filetype == "text/plain":
        content = uploaded_file.read().decode("utf-8", errors="ignore")
    elif filetype == "application/pdf":
        try:
            reader = PyPDF2.PdfReader(uploaded_file)
            content = "".join((page.extract_text() or "") for page in reader.pages)
        except Exception as e:
            st.error(f"PDF read error: {e}")
    elif filetype == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        try:
            doc = Document(uploaded_file)
            content = "\n".join(p.text for p in doc.paragraphs)
        except Exception as e:
            st.error(f"DOCX read error: {e}")

    if content.strip():
        c.execute("INSERT INTO resumes (filename, filetype, content) VALUES (?,?,?)",
                  (filename, filetype, content))
        conn.commit()
        st.success("Resume uploaded and saved to database.")
    else:
        st.warning("No text could be extracted from this file.")

# -------------------- Load job dataset robustly --------------------
HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]  # …/Main
candidates = [
    ROOT / "Jobdataset.csv",
    ROOT / "data" / "Jobdataset.csv",
    HERE.parent / "Jobdataset.csv",          # …/Main/pages/Jobdataset.csv (if you ever put it here)
    HERE.parent / "data" / "Jobdataset.csv", # …/Main/pages/data/Jobdataset.csv
]
csv_path = next((p for p in candidates if p.exists()), None)
if not csv_path:
    st.error("Could not find Jobdataset.csv. Put it at Main/Jobdataset.csv or Main/data/Jobdataset.csv.")
    st.stop()

df = pd.read_csv(csv_path)

# -------------------- Pick a resume to summarize --------------------
c.execute("SELECT id, filename FROM resumes ORDER BY id DESC")
rows = c.fetchall()
if rows:
    options = {row[1]: row[0] for row in rows}
    choice = st.selectbox("Pick a resume to summarize", list(options.keys()))
    if choice:
        resume_id = options[choice]
        c.execute("SELECT content FROM resumes WHERE id = ?", (resume_id,))
        resume_text = (c.fetchone() or [""])[0]

        st.text_area("Resume Preview", resume_text[:2000], height=200)

        if st.button("Summarize Resume with Gemini"):
            summary_prompt = (
                "Summarize the following resume and return the result strictly as JSON. "
                "Do not include explanations or extra text. Use this schema:\n\n"
                "{\n"
                '  "summary": "...",\n'
                '  "skills": ["...", "..."],\n'
                '  "experience": ["...", "..."],\n'
                '  "education": ["...", "..."]\n'
                "}\n\n"
                f"Resume:\n{resume_text}"
            )
            try:
                summary_response = model.generate_content([summary_prompt])
                raw = getattr(summary_response, "text", "") or ""
            except Exception as e:
                raw = f'{{"summary":"Model error: {e}","skills":[],"experience":[],"education":[]}}'

            # try to extract a JSON object if the model added prose
            try:
                match = re.search(r"\{.*\}", raw, re.DOTALL)
                json_text = match.group(0) if match else raw
                parsed = json.loads(json_text)
                st.subheader("Resume Summary")
                st.write(parsed.get("summary", ""))
                st.write("**Skills:**", ", ".join(parsed.get("skills", [])))
                st.write("**Experience:**", parsed.get("experience", []))
                st.write("**Education:**", parsed.get("education", []))
            except json.JSONDecodeError:
                st.warning("Gemini did not return valid JSON. Showing raw output:")
                st.text_area(raw[:2000], height=200)

# -------------------- Job search helpers --------------------
def find_relevant_jobs(query: str, df_: pd.DataFrame) -> pd.DataFrame:
    if not query:
        return df_.iloc[0:0][["Job_Title", "Company_Name", "Location", "Salary_Estimate"]]
    keywords = [w for w in query.lower().split() if w]
    mask = pd.Series(False, index=df_.index)
    for kw in keywords:
        mask = (
            mask
            | df_["Job_Title"].str.contains(kw, case=False, na=False)
            | df_["Company_Name"].str.contains(kw, case=False, na=False)
            | df_["Location"].str.contains(kw, case=False, na=False)
            | df_["Salary_Estimate"].str.contains(kw, case=False, na=False)
        )
    return df_.loc[mask, ["Job_Title", "Company_Name", "Location", "Salary_Estimate"]].head(20)

# -------------------- Chat loop --------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

user_prompt = st.chat_input("Ask about roles, skills, or paste a snippet of your resume...")
if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    filtered = find_relevant_jobs(user_prompt, df)

    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            try:
                response = model.generate_content(
                    [
                        "You are a helpful career assistant.",
                        f"User query: {user_prompt}",
                        "Use the listings below to tailor suggestions, if helpful:",
                        str(filtered.to_dict(orient="records")[:5]),
                    ],
                    generation_config=genai.types.GenerationConfig(
                        max_output_tokens=1024,
                        temperature=0.7,
                        top_p=0.8,
                        top_k=40,
                    ),
                )
                text = (getattr(response, "text", "") or "").strip() or "I couldn't generate a response."
            except Exception as e:
                text = f"Model error: {e}"

            st.markdown(text)

            if not filtered.empty:
                st.write("Here are some relevant job listings based on your input:")
                st.dataframe(filtered, use_container_width=True)
            else:
                st.write("_No relevant jobs found based on your input._")

    st.session_state.messages.append({"role": "assistant", "content": text})
