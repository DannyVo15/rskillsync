import streamlit as st
import google.generativeai as genai
import pandas as pd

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

<< << << < HEAD
# read csv file
df = pd.read_csv('data/Jobdataset.csv')
== == == =
# read csv file
df = pd.read_csv("data/Jobdataset.csv")
>>>>>> > e751993(Fix CSV path in recommendations.py to use relative path)


def find_relevant_jobs(query, df,):
    q = query.lower()
    keywords = q.split()

    mask = pd.Series([False] * len(df))
    for keyword in keywords:
        mask = mask | df['Job_Title'].str.contains(keyword, case=False, na=False) | df['Company_Name'].str.contains(
            keyword, case=False, na=False) | df['Location'].str.contains(keyword, case=False, na=False) | df['Salary_Estimate'].str.contains(keyword, case=False, na=False)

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

            if not filtered.empty:
                st.write(
                    "Here are some relevant job listings based on your input:")
                st.dataframe(
                    filtered[['Job_Title', 'Company_Name', 'Location', 'Salary_Estimate']].head(20))
            else:
                # Store the response in the session state to display it in future runs.
                st.write("No relevant jobs found based on your input.")

        st.session_state.messages.append(
            {"role": "assistant", "content": response.text}
        )
