import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="The Identity Echo Interface",
    page_icon="🛸",
    layout="centered",
    initial_sidebar_state="expanded",
)


def calculate_stats(message: str) -> tuple[int, int, float]:
    characters = len(message)
    words = len(message.split()) if message.strip() else 0
    tokens = characters / 4
    return characters, words, tokens


def get_completion_progress(name: str, message: str) -> int:
    if name.strip() and message.strip():
        return 100
    elif name.strip():
        return 50
    else:
        return 0


def format_timestamp() -> str:
    now = datetime.now()
    return now.strftime("%A, %d %B %Y  |  %I:%M:%S %p")


with st.sidebar:
    st.title("🛸 About")
    st.divider()
    st.markdown("### Application")
    st.info(
        "The Identity Echo Interface transmits your identity and message "
        "through our system, returning a structured echo with analytics."
    )
    st.divider()
    st.markdown("### 📋 Details")
    st.markdown("**Internship Name**")
    st.write("Mirai Virtual Summer Internship 2026")
    st.markdown("**Track**")
    st.write("🤖 AI Builder Track")
    st.markdown("**Developer**")
    st.write("👨‍💻 Aman Gupta")
    st.markdown("**Assignment**")
    st.write("Assignment 1 – Task Series")
    st.divider()
    st.caption("Built with ❤️ using Python & Streamlit")


st.title("🛸 The Identity Echo Interface")

st.markdown(
    """
    Welcome to the **Identity Echo Interface** — your personal message transmitter.

    **How to use:**
    1. Enter your **name** in the field below.
    2. Type any **message** you'd like to transmit.
    3. Hit **🚀 Transmit** to send it through the system.
    4. Watch the live stats update as you type!
    """
)

st.divider()

input_container = st.container()

with input_container:
    st.subheader("📡 Transmission Panel")

    col_name, col_spacer = st.columns([2, 1])

    with col_name:
        user_name = st.text_input(
            label="Your Name",
            placeholder="e.g. Ada Lovelace",
            help="Enter your full name so we can personalise the transmission.",
            key="input_name",
        )

    user_message = st.text_area(
        label="Your Message",
        placeholder="Type the message you wish to transmit…",
        help="Any text works — a greeting, a thought, or a question!",
        height=140,
        key="input_message",
    )

st.divider()

st.subheader("📊 Live Statistics")
st.caption("These metrics update in real-time as you type.")

chars, words, tokens_live = calculate_stats(user_message)

stat_col1, stat_col2, stat_col3 = st.columns(3)

with stat_col1:
    st.metric(label="🔤 Characters", value=chars, help="Total number of characters in your message.")

with stat_col2:
    st.metric(label="📝 Words", value=words, help="Total number of words in your message.")

with stat_col3:
    st.metric(label="🧠 Est. Tokens", value=f"{tokens_live:.2f}", help="Estimated token usage (characters ÷ 4).")

st.divider()

progress_value = get_completion_progress(user_name, user_message)

st.subheader("✅ Form Completion")

if progress_value == 0:
    progress_label = "0% – Start by filling in your name."
elif progress_value == 50:
    progress_label = "50% – Great start! Now add your message."
else:
    progress_label = "100% – All fields complete. Ready to transmit!"

st.caption(progress_label)
st.progress(progress_value / 100)

st.divider()

if user_message.strip():
    st.subheader("👁️ Message Preview")
    preview_container = st.container()
    with preview_container:
        st.markdown(f"> {user_message}")
    st.divider()

_, btn_col, _ = st.columns([1, 2, 1])

with btn_col:
    transmit_clicked = st.button(
        "🚀 Transmit",
        use_container_width=True,
        type="primary",
    )

if transmit_clicked:

    if not user_name.strip():
        st.error("Please provide your name.")

    elif not user_message.strip():
        st.warning("Please type a message to transmit.")

    else:
        st.divider()
        st.subheader("📬 Transmission Report")

        st.success(
            f"Transmission successful! Greetings, {user_name}. "
            f"We received your message: {user_message}"
        )

        characters = len(user_message)
        tokens = characters / 4

        st.info(
            f"System Check: Your message will consume approximately "
            f"{tokens:.2f} tokens from our context window."
        )

        st.caption(f"🕒 Transmitted on: **{format_timestamp()}**")

        st.divider()
        st.subheader("🔍 Message Analytics")

        detail_col1, detail_col2, detail_col3 = st.columns(3)

        with detail_col1:
            st.metric("🔤 Characters", characters)

        with detail_col2:
            final_words = len(user_message.split())
            st.metric("📝 Words", final_words)

        with detail_col3:
            st.metric("🧠 Tokens Used", f"{tokens:.2f}")

        st.balloons()

st.divider()

footer_col1, footer_col2 = st.columns([1, 1])

with footer_col1:
    st.caption("👨‍💻 Developed by **Aman Gupta**")

with footer_col2:
    st.caption("🎓 Mirai Virtual Summer Internship 2026")
