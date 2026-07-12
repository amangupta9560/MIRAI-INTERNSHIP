import streamlit as st
from google import genai
from google.genai import types
import os 
import json
import uuid
from dotenv import load_dotenv

st.title("The MULTIVERSE OF CHATBOTS")

STORAGE_FILE = "chat_history.json"

# Helper functions to load and save chat history persistently
def load_sessions():
    if os.path.exists(STORAGE_FILE):
        try:
            with open(STORAGE_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_sessions(sessions):
    try:
        with open(STORAGE_FILE, "w") as f:
            json.dump(sessions, f, indent=4)
    except Exception as e:
        st.error(f"Error saving chat history: {e}")

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize session state for persistent memory storage
if "sessions" not in st.session_state:
    st.session_state.sessions = load_sessions()

if "current_session_id" not in st.session_state:
    if st.session_state.sessions:
        st.session_state.current_session_id = st.session_state.sessions[0]["id"]
    else:
        new_id = str(uuid.uuid4())
        st.session_state.current_session_id = new_id
        st.session_state.sessions.append({
            "id": new_id,
            "title": "New Chat Session",
            "personality": "General AI Assistant",
            "temperature": 1.0,
            "messages": []
        })
        save_sessions(st.session_state.sessions)

# Find the currently active session
current_session = next((s for s in st.session_state.sessions if s["id"] == st.session_state.current_session_id), None)
if not current_session:
    current_session = st.session_state.sessions[0]
    st.session_state.current_session_id = current_session["id"]

# Sidebar layout configuration
with st.sidebar:
    st.subheader("🤖 Chat Controls")
    
    # Create a new session
    if st.button("➕ New Chat", use_container_width=True):
        new_id = str(uuid.uuid4())
        st.session_state.current_session_id = new_id
        st.session_state.sessions.insert(0, {
            "id": new_id,
            "title": "New Chat Session",
            "personality": "General AI Assistant",
            "temperature": 1.0,
            "messages": []
        })
        save_sessions(st.session_state.sessions)
        st.rerun()

    # List all saved sessions as buttons in the sidebar
    st.write("---")
    st.write("**Saved Chat History:**")
    for s in st.session_state.sessions:
        button_label = f"💬 {s['title']}"
        # Highlight active session
        if s["id"] == st.session_state.current_session_id:
            button_label = f"👉 **{s['title']}** (Active)"
            
        if st.button(button_label, key=f"session_btn_{s['id']}", use_container_width=True):
            st.session_state.current_session_id = s["id"]
            st.rerun()

    st.divider()
    
    # Model configuration
    personality_options = [
        "General AI Assistant", "An expert Hacker", "An angry Ravi Shastri", "A crazy Ronaldo fan", "Donald Trump"
    ]
    p_index = personality_options.index(current_session.get("personality", "General AI Assistant"))
    personality = st.selectbox("Who do you want to talk to?", options=personality_options, index=p_index)
    
    temperature = st.sidebar.slider("Temperature", min_value=0.0, max_value=2.0, value=float(current_session.get("temperature", 1.0)), step=0.1)

    # Sync settings with session data
    if personality != current_session.get("personality") or temperature != current_session.get("temperature"):
        current_session["personality"] = personality
        current_session["temperature"] = temperature
        save_sessions(st.session_state.sessions)

    st.divider()
    
    # Delete the current session
    if st.button("🗑️ Delete Current Chat", use_container_width=True):
        st.session_state.sessions = [s for s in st.session_state.sessions if s["id"] != st.session_state.current_session_id]
        save_sessions(st.session_state.sessions)
        if st.session_state.sessions:
            st.session_state.current_session_id = st.session_state.sessions[0]["id"]
        else:
            new_id = str(uuid.uuid4())
            st.session_state.current_session_id = new_id
            st.session_state.sessions.append({
                "id": new_id,
                "title": "New Chat Session",
                "personality": "General AI Assistant",
                "temperature": 1.0,
                "messages": []
            })
            save_sessions(st.session_state.sessions)
        st.rerun()

# Render Chat History on main panel
for message in current_session["messages"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Upgrade the Input UI
if user_message := st.chat_input("Say something:"):
    with st.chat_message("user"):
        st.write(user_message)
        
    # Save user message to memory
    current_session["messages"].append({"role": "user", "content": user_message})
    
    # Auto-title chat based on the first message
    if current_session["title"] == "New Chat Session":
        title = user_message[:25] + "..." if len(user_message) > 25 else user_message
        current_session["title"] = title
    
    save_sessions(st.session_state.sessions)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Connecting to the multiverse!......"):
            # Map history turns to types.Content (excluding the latest user message)
            history = []
            for msg in current_session["messages"][:-1]:
                role = "user" if msg["role"] == "user" else "model"
                history.append(types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=msg["content"])]
                ))
            
            # Setup instructions based on personality type
            if personality == "General AI Assistant":
                system_instruction = "You are a helpful, friendly, and knowledgeable AI assistant. Answer the user's questions clearly and accurately."
            else:
                system_instruction = f"You are acting as {personality}. Respond to the message sent by the user staying completely in character."
                
            # Initialize a new chat session using official client.chats.create
            chat = client.chats.create(
                model="gemini-2.5-flash",
                history=history,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    system_instruction=system_instruction
                )
            )
            # Send latest message using chat.send_message
            response = chat.send_message(user_message)
            st.write(response.text)
            
    # Save assistant response to memory
    current_session["messages"].append({"role": "assistant", "content": response.text})
    save_sessions(st.session_state.sessions)
    st.rerun()