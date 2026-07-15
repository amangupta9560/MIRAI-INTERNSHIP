import streamlit as st
import requests
import random
import urllib.parse

st.set_page_config(
    page_title="AI Image Studio",
    page_icon="🎨",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Outfit', sans-serif;
}

.main-title {
    font-size: 2.8rem;
    font-weight: 700;
    background: linear-gradient(135deg, #6366f1, #a855f7, #ec4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.2rem;
    text-align: center;
}

.subtitle {
    color: #9ca3af;
    font-size: 1.1rem;
    text-align: center;
    margin-bottom: 2rem;
}

section[data-testid="stSidebar"] {
    background-color: #0f172a;
    border-right: 1px solid #1e293b;
}

.image-card {
    background: rgba(30, 41, 59, 0.4);
    backdrop-filter: blur(12px);
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 1.5rem;
    margin-top: 1.5rem;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
}

div.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s ease;
    box-shadow: 0 4px 14px rgba(99, 102, 241, 0.3);
}

div.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
}

.stDownloadButton > button {
    background: linear-gradient(135deg, #10b981, #059669) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 14px rgba(16, 185, 129, 0.3) !important;
}

.stDownloadButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(16, 185, 129, 0.5) !important;
}
</style>
""", unsafe_allow_html=True)

if "image_data" not in st.session_state:
    st.session_state.image_data = None
if "image_prompt" not in st.session_state:
    st.session_state.image_prompt = None
if "image_style" not in st.session_state:
    st.session_state.image_style = None
if "surprise_prompt" not in st.session_state:
    st.session_state.surprise_prompt = None

st.sidebar.markdown("## ⚙️ Settings")
art_style = st.sidebar.selectbox(
    "Choose an art style:",
    ["Realistic", "Cartoon", "Abstract", "Fantasy", "Sci-Fi", "Vintage", "Anime"]
)

width = st.sidebar.slider(
    "Image Width (px):",
    min_value=256,
    max_value=1024,
    value=512,
    step=64
)

height = st.sidebar.slider(
    "Image Height (px):",
    min_value=256,
    max_value=1024,
    value=512,
    step=64
)

magic_enhance = st.sidebar.checkbox(" ✨ Enable Magic Enhance")

st.markdown('<h1 class="main-title">🎨 AI Image Studio</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Generate premium, high-resolution AI images with customized styles, sizes, and magic enhancements.</p>', unsafe_allow_html=True)

user_prompt = st.text_input("Describe the image you want to create:", placeholder="e.g., A golden retriever wearing sunglasses on a beach...")

surprise_prompts = [
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo",
    "A giant whale flying through the clouds",
    "A dragon working in a corporate office",
    "A futuristic city built inside a volcano"
]

col1, col2 = st.columns(2)
with col1:
    generate_btn = st.button("🚀 Generate Image", use_container_width=True)
with col2:
    surprise_btn = st.button(" 🎲 Surprise Me!", use_container_width=True)

def generate_image(prompt_text):
    with st.spinner("🔮 Bringing your imagination to life..."):
        full_prompt = f"{prompt_text}, make the art style: {art_style} style"
        if magic_enhance:
            full_prompt += (
                ", masterpiece, 8k resolution, highly detailed, "
                "trending on artstation, unreal engine 5 render"
            )
            
        encoded_prompt = urllib.parse.quote(full_prompt)
        url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}"
        
        try:
            response = requests.get(url)
            if response.status_code == 200:
                st.session_state.image_data = response.content
                st.session_state.image_prompt = prompt_text
                st.session_state.image_style = art_style
                st.success("✅ Image generated successfully!")
            else:
                st.error("❌ Failed to generate image from Pollinations API. Please try again.")
        except Exception as e:
            st.error(f"❌ Connection error: {e}")

if generate_btn:
    if user_prompt.strip():
        st.session_state.surprise_prompt = None
        generate_image(user_prompt)
    else:
        st.warning("⚠️ Please enter a prompt first.")

if surprise_btn:
    random_prompt = random.choice(surprise_prompts)
    st.session_state.surprise_prompt = random_prompt
    generate_image(random_prompt)

if st.session_state.image_data is not None:
    if st.session_state.surprise_prompt and st.session_state.image_prompt == st.session_state.surprise_prompt:
        st.info(f"🎲 **Surprise Prompt:** {st.session_state.surprise_prompt}")
        
    st.markdown('<div class="image-card">', unsafe_allow_html=True)
    st.image(
        st.session_state.image_data,
        caption=f"Style: {st.session_state.image_style} | Prompt: {st.session_state.image_prompt}",
        use_container_width=True
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    file_prefix = st.session_state.image_style.lower().replace(" ", "_")
    st.download_button(
        label="📥 Download Image",
        data=st.session_state.image_data,
        file_name=f"{file_prefix}_image.png",
        mime="image/png"
    )