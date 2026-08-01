import os
import urllib.parse
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(
    page_title="Life-OS: AI Wellbeing Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at top right, #1E1B4B 0%, #0F172A 45%, #020617 100%);
        color: #F8FAFC;
    }

    .main-header {
        background: linear-gradient(135deg, #6366F1 0%, #A855F7 50%, #EC4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin-bottom: 0.2rem;
    }

    .sub-header {
        color: #94A3B8;
        font-size: 1.05rem;
        font-weight: 400;
        margin-bottom: 2rem;
    }

    .glass-card {
        background: rgba(30, 41, 59, 0.45);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 22px;
        margin-bottom: 20px;
        box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    .glass-card:hover {
        border-color: rgba(99, 102, 241, 0.3);
        transform: translateY(-2px);
    }

    [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 700 !important;
        background: linear-gradient(180deg, #FFFFFF 0%, #CBD5E1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    [data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    section[data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.85);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }

    .section-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 9999px;
        background: rgba(99, 102, 241, 0.15);
        color: #818CF8;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 8px;
    }

    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #6366F1 0%, #A855F7 100%);
    }

    .avatar-container {
        border-radius: 20px;
        overflow: hidden;
        border: 2px solid rgba(168, 85, 247, 0.3);
        box-shadow: 0 12px 35px rgba(168, 85, 247, 0.15);
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_screentime_data(csv_path: str = "screentime.csv") -> pd.DataFrame:
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Dataset '{csv_path}' not found in root directory.")
    
    df = pd.read_csv(csv_path)
    required_cols = {"Date", "App", "Category", "Minutes"}
    if not required_cols.issubset(df.columns):
        missing = required_cols - set(df.columns)
        raise ValueError(f"CSV is missing required columns: {missing}")
    
    df["Date"] = pd.to_datetime(df["Date"]).dt.strftime('%Y-%m-%d')
    df["Minutes"] = pd.to_numeric(df["Minutes"], errors='coerce').fillna(0).astype(int)
    return df


def format_minutes_to_hours(minutes: int) -> str:
    hrs = minutes // 60
    mins = minutes % 60
    return f"{hrs} hr {mins} min"


def calculate_productivity_score(category_summary: pd.Series) -> int:
    total = category_summary.sum()
    if total == 0:
        return 0
    
    coding = category_summary.get("Coding", 0)
    education = category_summary.get("Education", 0)
    social = category_summary.get("Social Media", 0)
    entertainment = category_summary.get("Entertainment", 0)
    
    productive_weight = (coding * 1.2) + (education * 1.0)
    distraction_weight = (social * 0.8) + (entertainment * 0.7)
    
    raw_score = ((productive_weight - distraction_weight) / total) * 50 + 50
    return int(max(0, min(100, round(raw_score))))


def query_groq_coach(summary_text: str, total_hrs: float, goal_hrs: float) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "gsk_your_groq_api_key_here":
        return None

    try:
        client = Groq(api_key=api_key)
        
        system_prompt = """
You are a brutally honest but supportive AI productivity and wellbeing coach.

RULES & INSTRUCTIONS:
1. Never simply say "Use your phone less." That is generic advice.
2. Analyze every screen time category thoroughly based on the user's data provided.
3. CATEGORY SPECIFIC GUIDANCE:
   - If Social Media is high: Recommend engaging offline activities such as walking, gym, reading, journaling, meeting friends, meal preparation, cycling, or meditation.
   - If Entertainment is high: Suggest replacing binge-watching with healthier, active or creative hobbies.
   - If Coding is high: Praise discipline, focus, and technical output.
   - If Education is low: Recommend improving structured learning habits and focus blocks.
4. Mention both strengths and weaknesses based strictly on the daily breakdown.
5. Provide realistic, actionable advice.
6. MANDATORY ENDING: End your response with a section titled "Today's Challenge: <actionable 1-sentence challenge>".
7. STRICT LIMIT: Maximum response length must be under 250 words.
"""

        user_prompt = f"""
Daily Screen Time Summary:
{summary_text}

Total Screen Time: {total_hrs:.2f} hours
User Daily Goal: {goal_hrs} hours

Provide your coaching analysis according to your rules.
"""

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=400
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        st.error(f"Groq API Request Failed: {str(e)}")
        return None


def main():
    st.markdown('<div class="main-header">Life-OS: AI Wellbeing Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Personal Screen-Time Analytics & AI Productivity Coaching</div>', unsafe_allow_html=True)

    try:
        df = load_screentime_data("screentime.csv")
    except FileNotFoundError:
        st.error("**Error: `screentime.csv` file not found!** Please place the dataset in the root folder.")
        st.stop()
    except Exception as e:
        st.error(f"**Error loading CSV dataset:** {str(e)}")
        st.stop()

    if df.empty:
        st.warning("Dataset is empty. Please check your `screentime.csv` file.")
        st.stop()

    st.sidebar.markdown("### Dashboard Controls")
    
    available_dates = sorted(df["Date"].unique(), reverse=True)
    selected_date = st.sidebar.selectbox("Select Analytics Date", available_dates, index=0)

    selected_goal_hrs = st.sidebar.slider("Daily Screen-Time Goal (Hours)", min_value=1, max_value=10, value=6, step=1)
    st.sidebar.info(f"Target Goal: **{selected_goal_hrs} Hours / Day**")

    today_df = df[df["Date"] == selected_date]

    if today_df.empty:
        st.warning(f"No screen time recordings found for {selected_date}.")
        st.stop()

    today_total_minutes = today_df["Minutes"].sum()
    today_total_hours = today_total_minutes / 60.0
    formatted_total_time = format_minutes_to_hours(today_total_minutes)

    app_usage = today_df.groupby("App")["Minutes"].sum().sort_values(ascending=False)
    most_used_app = app_usage.index[0] if not app_usage.empty else "N/A"
    most_used_app_mins = app_usage.iloc[0] if not app_usage.empty else 0

    goal_minutes = selected_goal_hrs * 60
    diff_minutes = today_total_minutes - goal_minutes
    abs_diff = abs(diff_minutes)
    diff_formatted = format_minutes_to_hours(abs_diff)
    
    if diff_minutes > 0:
        delta_str = f"+{diff_formatted} over goal"
    else:
        delta_str = f"-{diff_formatted} under goal"

    st.markdown('<div class="section-badge">Today\'s Snapshot</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.metric(label="Today's Total Screen Time", value=formatted_total_time)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.metric(label="Most Used App", value=most_used_app, delta=f"{most_used_app_mins} min used")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.metric(
            label="Goal Difference",
            value=f"{selected_goal_hrs} hr Goal",
            delta=delta_str,
            delta_color="inverse"
        )
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-badge">Visual Analytics</div>', unsafe_allow_html=True)
    v_col1, v_col2 = st.columns([1.2, 1])

    with v_col1:
        st.markdown("#### 14-Day Screen Time Trend (Hours)")
        trend_df = df.groupby("Date")["Minutes"].sum().reset_index()
        trend_df["Hours"] = (trend_df["Minutes"] / 60.0).round(2)
        trend_df = trend_df.sort_values("Date")
        st.line_chart(trend_df, x="Date", y="Hours", height=280)

    with v_col2:
        st.markdown("#### Today's Screen Time by Category (Minutes)")
        cat_df = today_df.groupby("Category")["Minutes"].sum().reset_index()
        cat_df = cat_df.sort_values(by="Minutes", ascending=False)
        st.bar_chart(cat_df, x="Category", y="Minutes", height=280)

    st.markdown("#### Today's App Usage Breakdown")
    app_df = today_df.groupby(["App", "Category"])["Minutes"].sum().reset_index()
    app_df = app_df.sort_values(by="Minutes", ascending=False)
    st.bar_chart(app_df, x="App", y="Minutes", color="Category", height=240)

    st.markdown("<br>", unsafe_allow_html=True)

    b_col1, b_col2 = st.columns([1, 1])

    category_summary = today_df.groupby("Category")["Minutes"].sum()
    prod_score = calculate_productivity_score(category_summary)

    with b_col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### Productivity Score")
        st.metric(label="Daily Alignment Rating", value=f"{prod_score} / 100")
        st.progress(prod_score / 100.0)
        
        if prod_score >= 75:
            st.caption("High Focus Day: Outstanding productive allocation!")
        elif prod_score >= 50:
            st.caption("Balanced Day: Decent output with moderate distractions.")
        else:
            st.caption("High Distraction Warning: High social media / entertainment consumption.")
        st.markdown('</div>', unsafe_allow_html=True)

    with b_col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### Achievements & Insights")
        
        most_prod_cat = category_summary.idxmax() if not category_summary.empty else "N/A"
        least_prod_cat = category_summary.idxmin() if not category_summary.empty else "N/A"
        
        st.write(f"**Most Productive Focus:** {most_prod_cat} ({category_summary.get(most_prod_cat, 0)} mins)")
        st.write(f"**Highest Distraction Risk:** {least_prod_cat} ({category_summary.get(least_prod_cat, 0)} mins)")
        st.write(f"**Top App Consumer:** {most_used_app} ({most_used_app_mins} mins)")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-badge">AI Intelligence</div>', unsafe_allow_html=True)
    st.markdown("### Groq AI Wellbeing & Productivity Coach")

    summary_str = category_summary.to_string()

    if diff_minutes <= 0:
        st.success("**Status: Goal Achieved!** You maintained screen time within your selected limit.")
    elif diff_minutes <= 30:
        st.info("**Status: Near Limit!** You are slightly approaching/exceeding your daily goal threshold.")
    else:
        st.warning("**Status: Goal Exceeded!** Screen time is significantly above your daily goal limit.")

    ai_col, avatar_col = st.columns([1.4, 1])

    with ai_col:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key or groq_api_key == "gsk_your_groq_api_key_here":
            st.warning("**Groq API Key Required:** Please configure your `GROQ_API_KEY` inside `.env` to unlock the real-time AI Productivity Coach analysis.")
            st.code("GROQ_API_KEY=gsk_your_actual_key_here", language="env")
        else:
            with st.spinner("Groq AI is analyzing your daily screen habits..."):
                coach_response = query_groq_coach(
                    summary_text=summary_str,
                    total_hrs=today_total_hours,
                    goal_hrs=float(selected_goal_hrs)
                )
            
            if coach_response:
                st.markdown(coach_response)
            else:
                st.info("Unable to fetch Groq coach feedback. Check your API key or network connection.")
        st.markdown('</div>', unsafe_allow_html=True)

    with avatar_col:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### Guilt-Trip Avatar")
        st.caption("Dynamic AI visual representation based on today's habit balance")

        social_mins = category_summary.get("Social Media", 0)
        entertainment_mins = category_summary.get("Entertainment", 0)
        coding_mins = category_summary.get("Coding", 0)
        
        if (social_mins + entertainment_mins > coding_mins) or (today_total_hours > selected_goal_hrs):
            prompt = "A tired student hypnotized by glowing social media apps in a dark room, cyber-dystopian digital art style, dramatic illumination, high detailed render"
        else:
            prompt = "A disciplined warrior focused on coding while ignoring distractions, futuristic neon blue theme, high resolution digital artwork, cinematic"

        encoded_prompt = urllib.parse.quote(prompt)
        image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=800&height=600&nologo=true"

        st.image(image_url, caption="Real-time Visual Feedback", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()
