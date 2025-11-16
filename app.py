# --- AFTER ---
import streamlit as st
from google import genai
import time
import os

# Load API key from environment variable
api_key = os.environ.get("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY environment variable not set. Please set it to run the app.")
    st.stop()

# Create a client with the API key
client = genai.Client(api_key=api_key)

# --- End of change ---
# (The rest of your app.py file stays the same)

# --- Gemini API Functions ---

def upload_file(file_path):
    """Uploads a file using the new google-genai SDK."""
    print(f"Uploading file '{file_path}'...")
    try:
        # Upload the file
        file_response = client.files.upload(file=file_path)
        print(f"File uploaded successfully: {file_response.name}")
        return file_response
    except Exception as e:
        print(f"Error uploading file: {e}")
        return None

def ask_question(files, question, model_name="gemini-2.5-flash"):
    """Asks a question to the model using uploaded files as context and includes citations."""
    print(f"Asking question: '{question}' using {len(files)} file(s)")
    try:
        from google.genai import types
        
        # Build contents with question and files
        contents = [question] + files
        
        # Generate content with citation metadata
        response = client.models.generate_content(
            model=model_name,
            contents=contents,
            config=types.GenerateContentConfig(
                temperature=0.7,
                top_p=0.95,
            )
        )
        
        # Extract text and format with citations if available
        answer_text = response.text
        
        # Add citations from files if available
        citations = "\n\n---\n**Sources:**\n"
        for file in files:
            file_name = file.display_name or file.name
            citations += f"- {file_name}\n"
        
        return answer_text + citations
    except Exception as e:
        print(f"Error generating answer: {e}")
        return "Sorry, I encountered an error while processing your question."

# --- End of Gemini API Functions ---

# We will add the Streamlit UI code below this

# --- Streamlit UI ---

st.set_page_config(page_title="Smart Doc Q&A", page_icon="📄")
st.title("📄 Smart Doc Q&A")
st.caption("Chat with any document using the Google Gemini API")

# --- Session State Management ---

# 1. Initialize uploaded files list
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

# 2. Initialize file hashes to prevent duplicate uploads
if "uploaded_file_hashes" not in st.session_state:
    st.session_state.uploaded_file_hashes = set()

# 3. Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- UI Components ---

# Sidebar for file upload
with st.sidebar:
    st.header("Upload Your Documents")
    uploaded_file = st.file_uploader("Upload a PDF, DOCX, TXT, or JSON file", type=["pdf", "docx", "txt", "json"])

    if uploaded_file is not None:
        # Create a unique hash for the file to prevent duplicate uploads
        import hashlib
        file_hash = hashlib.md5(uploaded_file.getbuffer()).hexdigest()
        
        # Only upload if this file hasn't been uploaded before
        if file_hash not in st.session_state.uploaded_file_hashes:
            # Save the file temporarily to upload it
            with st.spinner(f"Uploading '{uploaded_file.name}'... This may take a moment."):
                # Create a temporary file path
                temp_file_path = os.path.join("/tmp", uploaded_file.name)
                with open(temp_file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Upload the file using the new API
                file_response = upload_file(temp_file_path)
                
                if file_response:
                    st.success(f"File '{uploaded_file.name}' uploaded!")
                    st.session_state.uploaded_files.append(file_response)
                    st.session_state.uploaded_file_hashes.add(file_hash)
                    # Add a message to the chat
                    st.session_state.messages.append(
                        {"role": "assistant", "content": f"I've finished reading '{uploaded_file.name}'. Ask me anything about it!"}
                    )
                else:
                    st.error("File upload failed. Please try again.")
                
                # Clean up the temporary file
                os.remove(temp_file_path)
        else:
            st.info(f"File '{uploaded_file.name}' is already uploaded.")
    
    # Show uploaded files
    if st.session_state.uploaded_files:
        st.subheader("Uploaded Files")
        for file in st.session_state.uploaded_files:
            st.write(f"✓ {file.display_name or file.name}")

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask me a question about your documents..."):
    if not st.session_state.uploaded_files:
        st.error("Please upload a document first!")
    else:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)

        # Display assistant response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            with st.spinner("Thinking..."):
                # Get the assistant's response
                full_response = ask_question(st.session_state.uploaded_files, prompt)
                message_placeholder.markdown(full_response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": full_response})

