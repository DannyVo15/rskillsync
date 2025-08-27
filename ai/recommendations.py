import streamlit as st
import google.generativeai as genai
# Show title and description.
st.title("Rowdy Skillsync - Job Recommender")
st.write(
    "Enter your resume or questions below to generate responses and find jobs cattered to your skillset!. "
    
)

# Ask user for their OpenAI API key via `st.text_input`.
# Alternatively, you can store the API key in `./.streamlit/secrets.toml` and access it
# via `st.secrets`, see https://docs.streamlit.io/develop/concepts/connections/secrets-management
genai_api_key = "AIzaSyDDtu-jsbbGqvKev_MHdQaj5ldqVlXrIRU"

    # Create an OpenAI client.
genai.configure(api_key=genai_api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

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

        # Generate a response using the OpenAI API.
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
        st.session_state.messages.append(
            {"role": "assistant", "content": response.text}
        )
        # Stream the response to the chat using `st.write_stream`, then store it in 
        # session state.
       