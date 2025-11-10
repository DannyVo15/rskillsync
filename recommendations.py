import streamlit as st
import google.generativeai as genai
import pandas as pd
import PyPDF2 
import docx 
import json
import sqlite3
# Show title and description.
st.title("Rowdy Skillsync - Job Recommender")
st.write(
    "Enter your resume or questions below to generate responses and find jobs cattered to your skillset!. "
    
)

# Hardcoded API key.
genai_api_key = "AIzaSyDDtu-jsbbGqvKev_MHdQaj5ldqVlXrIRU"

# Create an genAI client.
genai.configure(api_key=genai_api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

conn = sqlite3.connect('jobs.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS resumes
             (id INTEGER PRIMARY KEY AUTOINCREMENT, 
             filename TEXT,
            filetype TEXT,
            content TEXT)''')
conn.commit()


uploaded_file = st.file_uploader("Upload Resume", type=['txt', 'pdf', 'docx'])
if uploaded_file:
    filename = uploaded_file.name
    filetype = uploaded_file.type

    # Extract text
    content = ""
    if filetype == "text/plain":
        content = str(uploaded_file.read(), "utf-8")
    elif filetype == "application/pdf":
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        content = "".join([page.extract_text() for page in pdf_reader.pages])
    elif filetype == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc_file = docx.Document(uploaded_file)
        content = "\n".join([p.text for p in doc_file.paragraphs])


    c.execute("INSERT INTO resumes (filename, filetype, content) VALUES (?, ?, ?)",
            (filename, filetype, content))
    conn.commit()
    st.success("Resume uploaded and saved to database.")

df = pd.read_csv('data/Jobdataset.csv')

c.execute("SELECT id, filename FROM resumes ORDER BY id DESC")
rows = c.fetchall()
if rows:
    resume_options = {row[1]: row[0] for row in rows}
    choice = st.selectbox("Pick a resume to summarize", list(resume_options.keys()))

    if choice:
        resume_id = resume_options[choice]
        c.execute("SELECT content FROM resumes WHERE id = ?", (resume_id,))
        resume_text = c.fetchone()[0]

        st.text_area("Resume Preview", resume_text[:2000], height=200)

        # --- Summarize with Gemini ---
        if st.button("Summarize Resume with Gemini"):
            summary_prompt = (
                "Summarize this resume in JSON format with keys: "
                "'summary', 'skills', 'experience', and 'education'.\n\n"
                f"{resume_text}"
            )
            summary_response = model.generate_content([summary_prompt])
            summary_text = ""
            if summary_response.candidates:
                parts = summary_response.candidates[0].content.parts
                if parts:
                    summary_text = parts[0].text
            # --- Parse JSON safely ---
            try:
                parsed = json.loads(summary_text)
                st.subheader("Parsed Resume Summary")
                st.write(parsed.get("summary", ""))
                st.write("**Skills:**", ", ".join(parsed.get("skills", [])))
                st.write("**Experience:**", parsed.get("experience", []))
                st.write("**Education:**", parsed.get("education", []))
            except json.JSONDecodeError:
                st.warning("Gemini did not return valid JSON. Showing raw output instead:")
                st.text(summary_text)

def find_relevant_jobs(query, df,):
    q=query.lower()
    keywords = q.split()

    mask = pd.Series([False] * len(df))
    for keyword in keywords:
        mask = mask| df['Job_Title'].str.contains(keyword, case=False, na=False) | df['Company_Name'].str.contains(keyword, case=False, na=False) | df['Location'].str.contains(keyword, case=False, na=False) | df['Salary_Estimate'].str.contains(keyword, case=False, na=False)

    filtered_df = df[mask]
    if not filtered_df.empty:
        return filtered_df[['Job_Title', 'Company_Name', 'Location', 'Salary_Estimate']].head(20)
    else:
        return "No relevant jobs found."
    
def ask_job_recommendation(questions, df_subset):
    sample_data = df_subset if isinstance(df_subset, str) else df_subset[:5]
    prompt = f"Based on the following job listings: {sample_data},can you recommend some suitable job options for me?"
    response = model.generate_content([prompt])
    return response.text

prompt = ""

    # Create a session state variable to store the chat messages. This ensures that the
    # messages persist across reruns.
if "messages" not in st.session_state:
    st.session_state.messages = []

    # Display the existing chat messages via `st.chat_message`.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

    # Create a chat input field to allow the user to enter a message. This will display
    # automatically at the bottom of the page.
if prompt := st.chat_input("What is up?"):

        # Store and display the current prompt.
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Find relevant jobs based on user input
    filtered = find_relevant_jobs(prompt, df)
        # Generate a response using the GenAI API.
    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            response = model.generate_content(
                [prompt],
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=1024,
                    temperature=0.7,
                    top_p=0.8,
                    top_k=40,
                    stop_sequences=["\n\n"],
                )
            )

            st.markdown(response.text)

            if isinstance(filtered, pd.DataFrame) and not filtered.empty:
                st.write("Here are some relevant job listings based on your input:")
                st.dataframe(filtered[['Job_Title', 'Company_Name', 'Location', 'Salary_Estimate']].head(20))
            else:
                st.write("No relevant jobs found based on your input.")# Store the response in the session state to display it in future runs.
        
        st.session_state.messages.append(
            {"role": "assistant", "content": response.text}
        )
        