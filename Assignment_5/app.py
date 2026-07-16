import os
import json
import urllib.parse
import requests
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv

# Set page config
st.set_page_config(
    page_title="AI Visual Novel",
    page_icon="🎭",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Outfit', sans-serif;
    background-color: #0b0f19;
    color: #e2e8f0;
}

.main-title {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(135deg, #6366f1, #a855f7, #ec4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.1rem;
    text-align: center;
}

.subtitle {
    color: #9ca3af;
    font-size: 1.1rem;
    text-align: center;
    margin-bottom: 2rem;
}

.story-card {
    background: rgba(30, 41, 59, 0.45);
    backdrop-filter: blur(16px);
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 1.8rem;
    margin-top: 1.2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    font-size: 1.2rem;
    line-height: 1.6;
    color: #f1f5f9;
}

.setting-badge {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 600;
    margin-right: 8px;
    display: inline-block;
    box-shadow: 0 2px 8px rgba(99, 102, 241, 0.3);
}

.setting-badge-style {
    background: linear-gradient(135deg, #ec4899, #f43f5e);
}

section[data-testid="stSidebar"] {
    background-color: #070a13;
    border-right: 1px solid #1e293b;
}

/* Choices styling */
.choice-header {
    font-size: 1.2rem;
    font-weight: 600;
    color: #a78bfa;
    margin-top: 1.5rem;
    margin-bottom: 0.8rem;
}

/* Override standard streamlit buttons to look like visual novel choices */
div.stButton > button {
    width: 100%;
    background: rgba(30, 41, 59, 0.6);
    color: #f1f5f9 !important;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    padding: 0.8rem 1.2rem;
    font-size: 1.05rem;
    font-weight: 500;
    transition: all 0.25s ease;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
    text-align: left !important;
    display: block;
}

div.stButton > button:hover {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border-color: transparent !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.45);
}

div.stButton > button:active {
    transform: translateY(0);
}

/* Primary Action Button (Start Story) */
div.stButton > button[data-testid="baseButton-secondary"] {
    /* Style for secondary buttons if needed, but standard is fine */
}
</style>
""", unsafe_allow_html=True)

# State File Path for Persistence
STATE_FILE = Path(__file__).resolve().parent / "story_state.json"

def save_state():
    """Saves the current visual novel state to a JSON file for persistence across browser refreshes."""
    state = {
        "started": st.session_state.started,
        "genre": st.session_state.genre,
        "art_style": st.session_state.art_style,
        "messages": st.session_state.messages,
        "current_story": st.session_state.current_story,
        "image_path": st.session_state.image_path,
        "audio_path": st.session_state.audio_path,
        "step_counter": st.session_state.step_counter,
    }
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def load_state():
    """Loads the visual novel state from the JSON file if it exists."""
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, "r") as f:
                state = json.load(f)
            st.session_state.started = state.get("started", False)
            st.session_state.genre = state.get("genre", "Fantasy")
            st.session_state.art_style = state.get("art_style", "Anime")
            st.session_state.messages = state.get("messages", [])
            st.session_state.current_story = state.get("current_story", None)
            st.session_state.image_path = state.get("image_path", None)
            st.session_state.audio_path = state.get("audio_path", None)
            st.session_state.step_counter = state.get("step_counter", 1)
            return True
        except Exception:
            pass
    return False

def reset_state():
    """Deletes the state file and resets session state to default values."""
    if STATE_FILE.exists():
        try:
            STATE_FILE.unlink()
        except Exception:
            pass
    st.session_state.started = False
    st.session_state.genre = "Fantasy"
    st.session_state.art_style = "Anime"
    st.session_state.messages = []
    st.session_state.current_story = None
    st.session_state.image_path = None
    st.session_state.audio_path = None
    st.session_state.step_counter = 1

# Initialize Session State
if "initialized" not in st.session_state:
    st.session_state.initialized = True
    if not load_state():
        st.session_state.started = False
        st.session_state.genre = "Fantasy"
        st.session_state.art_style = "Anime"
        st.session_state.messages = []
        st.session_state.current_story = None
        st.session_state.image_path = None
        st.session_state.audio_path = None
        st.session_state.step_counter = 1

# Cache Groq client creation
@st.cache_resource
def get_groq_client():
    from groq import Groq
    
    # Load .env file
    env_path = Path(__file__).resolve().parent / ".env"
    load_dotenv(dotenv_path=env_path)
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)

client = get_groq_client()

# Block app execution if GROQ API key is missing
if not client:
    st.error("🔑 **GROQ_API_KEY is missing!**")
    st.info("To use this Visual Novel app, please add your Groq API key to the `.env` file in the project folder.")
    st.code("GROQ_API_KEY=gsk_your_actual_key_here")
    st.markdown("Once added, please refresh the browser tab.")
    st.stop()

def generate_image(prompt_text):
    """Downloads an image from Pollinations.ai based on the prompt and saves it locally."""
    # Append the selected art style for style enforcement
    enhanced_prompt = f"{prompt_text}, {st.session_state.art_style} style, digital art, masterpiece, detailed"
    encoded_prompt = urllib.parse.quote(enhanced_prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=512&height=512&nologo=true&seed={os.urandom(4).hex()}"
    
    # Create images folder if not exists
    img_dir = Path(__file__).resolve().parent / "images"
    img_dir.mkdir(exist_ok=True)
    img_path = img_dir / f"step_{st.session_state.step_counter}.png"
    
    try:
        response = requests.get(url, timeout=20)
        if response.status_code == 200:
            with open(img_path, "wb") as f:
                f.write(response.content)
            st.session_state.image_path = str(img_path)
        else:
            raise Exception(f"Server returned status code {response.status_code}")
    except Exception:
        # Phase 5: Fail-safe. Show toast and proceed without image crash
        st.toast("Image server busy...")
        st.session_state.image_path = None

def generate_audio(text):
    """Generates audio narration from text using gTTS and saves it locally."""
    audio_path = Path(__file__).resolve().parent / "generated_audio.mp3"
    try:
        from gtts import gTTS
        # Clean text from special characters or choices indicators
        tts = gTTS(text=text, lang='en', slow=False)
        tts.save(str(audio_path))
        st.session_state.audio_path = str(audio_path)
    except Exception:
        # Fail-safe. Show toast and proceed without audio crash
        st.toast("Audio narration server busy...")
        st.session_state.audio_path = None

def generate_next_story_step():
    """Queries Groq to generate the next part of the story in JSON format."""
    system_prompt = f"""You are the game master/narrator of an interactive Visual Novel adventure.
You write in the genre of "{st.session_state.genre}" and the visuals are in "{st.session_state.art_style}" style.
Your task is to write the story segment-by-segment. After each segment, provide 2 or 3 interactive choices for the player to decide their next action.
Maintain a high level of suspense, drama, and immersion.

CRITICAL: You MUST respond ONLY in valid JSON. Do NOT wrap the JSON in markdown code blocks (e.g., do not use ```json ... ```).
Return a JSON object with this exact schema:
{{
  "story_text": "2-4 sentences describing the current scene, developments, and sensory details.",
  "image_prompt": "A detailed illustration description for an AI image generator (e.g. Stable Diffusion) reflecting this scene. Include the setting, lighting, characters, and explicitly state that it is in '{st.session_state.art_style}' style.",
  "options": [
    "Short action choice 1 (under 8 words)",
    "Short action choice 2 (under 8 words)",
    "Short action choice 3 (under 8 words)"
  ]
}}"""

    messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            response_format={"type": "json_object"},
            temperature=0.75,
        )
        content = response.choices[0].message.content
        
        # Parse JSON
        story_data = json.loads(content)
        st.session_state.current_story = story_data
        
        # Append the assistant's reply (the generated JSON) to the chat logs
        st.session_state.messages.append({"role": "assistant", "content": content})
        
        # Generate and save visual + audio elements
        generate_image(story_data.get("image_prompt", ""))
        generate_audio(story_data.get("story_text", ""))
        save_state()
        
    except Exception as e:
        st.error(f"❌ Error generating story content: {e}")
        # Create a default fallback so the app does not crash
        fallback_story = {
            "story_text": "A dark mist swirls around you, disrupting the thread of time. The path forward remains unclear, but you must choose to proceed.",
            "image_prompt": "A mysterious dark fog swirling in a void, fantasy illustration",
            "options": [
                "Try to step forward",
                "Look around for clues",
                "Wait for the mist to clear"
            ]
        }
        st.session_state.current_story = fallback_story
        st.session_state.messages.append({"role": "assistant", "content": json.dumps(fallback_story)})
        generate_image(fallback_story["image_prompt"])
        generate_audio(fallback_story["story_text"])
        save_state()

# --- UI Layout ---

# Sidebar for Settings
with st.sidebar:
    st.markdown("### ⚙️ Visual Novel Settings")
    
    # Let the user configure settings only if they haven't started yet
    if not st.session_state.started:
        genre_input = st.selectbox(
            "Select Genre:",
            ["Fantasy", "Horror", "Sci-Fi", "Mystery"]
        )
        art_style_input = st.selectbox(
            "Select Art Style:",
            ["Anime", "Realistic", "Pixar", "Cyberpunk", "Oil Painting"]
        )
    else:
        # Display current active settings as badges when game is running
        st.markdown(f"**Active Genre:**")
        st.markdown(f'<span class="setting-badge">{st.session_state.genre}</span>', unsafe_allow_html=True)
        st.markdown(f"**Art Style:**")
        st.markdown(f'<span class="setting-badge setting-badge-style">{st.session_state.art_style}</span>', unsafe_allow_html=True)
        st.markdown(f"**Step:** `{st.session_state.step_counter}`")
        
        st.write("---")
        if st.button("🔄 Reset / Start New Story", use_container_width=True):
            reset_state()
            st.rerun()

# Main Page UI
if not st.session_state.started:
    st.markdown('<h1 class="main-title">🎭 AI Visual Novel</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">An interactive, choose-your-own-adventure storytelling experience driven by AI and rich visuals.</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎬 Start Story", use_container_width=True):
            st.session_state.genre = genre_input
            st.session_state.art_style = art_style_input
            st.session_state.started = True
            st.session_state.messages = []
            st.session_state.step_counter = 1
            st.session_state.current_story = None
            
            # Initial prompt to start the novel
            initial_prompt = f"Start a new interactive visual novel. Introduce the initial scene and setting, and give the player choices."
            st.session_state.messages.append({"role": "user", "content": initial_prompt})
            
            with st.spinner("🔮 Weaving the first chapter..."):
                generate_next_story_step()
            st.rerun()

else:
    # Game is in progress
    st.markdown(f'<h1 class="main-title">{st.session_state.genre} Adventure</h1>', unsafe_allow_html=True)
    
    # Retrieve current story data
    story = st.session_state.current_story
    
    if story:
        # 1. Display Image
        if st.session_state.image_path and os.path.exists(st.session_state.image_path):
            st.image(st.session_state.image_path, use_container_width=True)
        else:
            # Fallback if image generation failed
            st.info("🖼️ *Visual rendering currently unavailable. Focus on the words and audio...*")
            
        # 2. Display Story Narration
        st.markdown(f'<div class="story-card">{story.get("story_text", "")}</div>', unsafe_allow_html=True)
        
        # 3. Display Audio Narration
        if st.session_state.audio_path and os.path.exists(st.session_state.audio_path):
            st.audio(st.session_state.audio_path, format="audio/mp3")
            
        st.markdown('<p class="choice-header">What will you do next?</p>', unsafe_allow_html=True)
        
        # 4. Display Choice Buttons
        options = story.get("options", [])
        for idx, option in enumerate(options):
            # Using unique key per option-step combination
            if st.button(option, key=f"choice_{st.session_state.step_counter}_{idx}", use_container_width=True):
                # Append user selection to conversation history
                st.session_state.messages.append({"role": "user", "content": option})
                st.session_state.step_counter += 1
                
                with st.spinner("🔮 Deciding your fate..."):
                    generate_next_story_step()
                st.rerun()
    else:
        st.warning("⚠️ Story state could not be loaded. Please reset.")
        if st.button("Reset Game"):
            reset_state()
            st.rerun()
