# ⚡ Life-OS: AI Wellbeing & Productivity Dashboard

An enterprise-grade, glassmorphic SaaS dashboard built using **Streamlit**, **Pandas**, **Groq API (Llama-3.3-70b-versatile)**, and **Pollinations AI**. Developed as **Assignment 7** for the **MirAI Virtual Summer Internship 2026 – AI Builder Track**.

The application analyzes daily screen-time data, aggregates app usage across categories, calculates a dynamic **Productivity Score (0–100)**, generates visual analytics (14-day trends & category breakdowns), and leverages an AI productivity coach using the Groq API alongside an AI-generated **Guilt-Trip Avatar** visual reflection.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.46+-FF4B4B?style=flat-square&logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=flat-square&logo=pandas)
![Groq](https://img.shields.io/badge/API-Groq%20Llama%203.3-orange?style=flat-square)
![Pollinations AI](https://img.shields.io/badge/API-Pollinations%20AI-blueviolet?style=flat-square)

---

## 📋 Table of Contents

- [About the Project](#-about-the-project)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Project Architecture & Workflow](#-project-architecture--workflow)
- [Project Structure](#-project-structure)
- [Installation & Setup](#-installation--setup)
- [How to Use](#-how-to-use)
- [AI Coaching Rules & Persona](#-ai-coaching-rules--persona)
- [Innovation: Guilt-Trip Avatar](#-innovation-guilt-trip-avatar)
- [Error Handling & Resilience](#-error-handling--resilience)
- [Learning Outcomes](#-learning-outcomes)
- [Author & Credits](#-author--credits)

---

## 🚀 About the Project

**Life-OS** transforms static screen-time tracking into an actionable, AI-driven wellbeing experience. Traditional screen-time apps only provide basic bar charts without personalized guidance. **Life-OS** acts as a brutally honest yet supportive AI productivity coach, analyzing habit distributions (Coding, Education, Social Media, Entertainment, Communication) against user-defined daily goals.

### 🌟 Design Philosophy
- **Dark Premium Glassmorphism UI**: Inspired by high-end commercial SaaS platforms, featuring background blur filters, sleek metric cards, custom CSS typography (`Plus Jakarta Sans`), and vibrant linear gradients.
- **Single-File Architecture**: Clean modular design entirely contained within `app.py`.
- **Zero-Crash Fail-Safes**: Gracefully handles missing API keys, corrupt CSV files, and network timeouts.

---

## ✨ Key Features

### 🎛️ Interactive Controls & Custom Goals
- **Date Selector**: Browse analytics for any date recorded in `screentime.csv` using `st.selectbox()`.
- **Daily Goal Slider**: Select screen-time targets from **1 to 10 Hours** via `st.slider()`.

### 📊 Top KPI Cards (`st.columns`)
- **Today's Total Screen Time**: Formatted into readable `Hours + Minutes` (e.g., `6 hr 45 min`).
- **Most Used App**: Automatically identified top app for the selected day.
- **Goal Difference**: Dynamic goal comparison using `delta_color="inverse"` (exceeding goals displays a **red positive delta**, staying below goals displays a **green negative delta**).

### 📈 Multi-Dimensional Data Visualizations
- **14-Day Screen Time Trend**: Rendered with `st.line_chart()` showing screen-time evolution.
- **Today's Screen Time by Category**: Rendered with `st.bar_chart()` highlighting category split.
- **App Usage Breakdown**: Granular view of specific app consumption sorted in descending order.

### 🏆 Productivity Score & Achievements
- **0–100 Alignment Rating**: Weighted score praising productive habits (Coding & Education) while penalizing excessive distractions (Social Media & Entertainment).
- **Achievements Badges**: Displays *Most Productive Category*, *Highest Distraction Risk*, and *Top App Consumer*.

### 🤖 Groq AI Wellbeing & Productivity Coach
- Queries `llama-3.3-70b-versatile` with category aggregations.
- Enforces strict coaching persona: provides actionable alternatives (walking, gym, reading, journaling, meal prep, cycling, meditation), praises discipline for high coding, and ends with **Today's Challenge**.

### 🎭 Innovation: Guilt-Trip Avatar
- Automatically generates custom AI prompts reflecting the user's focus vs. distraction ratio.
- Fetches real-time visual art from **Pollinations AI** (`https://image.pollinations.ai/prompt/...`).

---

## 🛠 Tech Stack

| Technology | Purpose | Key Feature / API |
| --- | --- | --- |
| **Python 3.10+** | Language | Core data transformation & scripting |
| **Streamlit** | Framework | Responsive UI, state management, glassmorphism CSS injection |
| **Pandas** | Data Processing | CSV parsing, aggregation (`groupby`), time calculation |
| **Groq API** | AI Engine | `llama-3.3-70b-versatile` model |
| **Pollinations AI** | Image Generation | Dynamic prompt-based text-to-image API |
| **python-dotenv** | Security | Environment configuration management |

---

## 🔄 Project Architecture & Workflow

```text
            User Opens Life-OS App
                      │
                      ▼
         Load screentime.csv (pd.read_csv)
                      │
                      ▼
      Select Date & Daily Goal (1-10 Hours)
                      │
                      ├──────────────────────────┐
                      ▼                          ▼
            Calculate Top KPIs          Generate Visual Charts
           • Total Screen Time          • 14-Day Line Trend
           • Top Used App               • Category Bar Chart
           • Goal Delta (+/-)           • App Usage Breakdown
                      │                          │
                      └────────────┬─────────────┘
                                   │
                                   ▼
                       Compute Productivity Score
                       (Weighted Productive Ratio)
                                   │
                                   ▼
                     Aggregate Data (Category.to_string())
                                   │
                      ┌────────────┴────────────┐
                      ▼                         ▼
             Call Groq API Coach       Generate Guilt-Trip Avatar
         (llama-3.3-70b-versatile)     (Pollinations AI Prompt)
                      │                         │
                      └────────────┬────────────┘
                                   │
                                   ▼
                       Render Full Glassmorphism
                             Dashboard
```

---

## 📁 Project Structure

```text
Assignment_7/
├── app.py              # Main application code (single-file architecture)
├── screentime.csv      # 14-day sample dataset (Date, App, Category, Minutes)
├── .env                # API Keys & secrets (GROQ_API_KEY)
├── requirements.txt    # Python dependency manifest
└── README.md           # Comprehensive project documentation
```

---

## ⚙️ Installation & Setup

### Prerequisites
- **Python 3.10** or higher
- **Groq API Key** (Get yours from [console.groq.com](https://console.groq.com))

### Quickstart Guide

1. **Navigate to the assignment directory**:
   ```bash
   cd Assignment_7
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your API Key**:
   Open the `.env` file and replace the placeholder:
   ```env
   GROQ_API_KEY=gsk_your_actual_groq_api_key
   ```

4. **Launch the Streamlit App**:
   ```bash
   streamlit run app.py
   ```

---

## 🤖 AI Coaching Rules & Persona

The AI Coach is configured with strict behavioral constraints:
1. **Persona**: A brutally honest but supportive productivity coach.
2. **Category Specific Recommendations**:
   - **High Social Media**: Recommends walking, gym, reading, journaling, meeting friends, meal preparation, cycling, or meditation.
   - **High Entertainment**: Recommends replacing binge-watching with healthier active hobbies.
   - **High Coding**: Praises focus, discipline, and technical execution.
   - **Low Education**: Advises structured study blocks and learning routines.
3. **Format**: Mentions strengths, weaknesses, and ends with **"Today's Challenge: <actionable 1-sentence challenge>"** under 250 words.

---

## 🎭 Innovation: Guilt-Trip Avatar

Instead of standard text audio tools, **Life-OS** features a visual **Guilt-Trip Avatar**.
- **Distracted State** (High Social Media / Entertainment / Over Goal): Generates an illustration of a hypnotized student glued to glowing screens in a dark room.
- **Flow State** (High Coding / Education / Under Goal): Generates an illustration of a disciplined cyber warrior focused at a dual-monitor terminal.

Images are dynamically generated via **Pollinations AI** without requiring local storage or extra dependencies.

---

## 🛡️ Error Handling & Resilience

- **Missing Dataset (`screentime.csv`)**: Displays a clear warning dialog (`st.error`) with step-by-step instructions.
- **Missing / Invalid API Key**: Displays an inline alert box guiding the user to configure `.env`.
- **API Failure or No Internet**: Catches exceptions during API execution and keeps dashboard charts intact without crashing.

---

## 🎓 Learning Outcomes

Through building **Life-OS**, key technical competencies demonstrated include:
- Designing commercial-grade dark glassmorphic UIs using custom CSS injection in Streamlit.
- Performing Pandas data aggregation, string formatting, and score calculations.
- Integrating LLM APIs (Groq) with structured prompts and strict output constraints.
- Implementing dynamic visual avatars via public REST image generation APIs.
- Structuring clean, maintainable Python applications adhering to production standards.

---

## 👤 Author & Credits

- **Developer**: Aman Gupta
- **Program**: Mirai Virtual Summer Internship 2026 – AI Builder Track
- **Assignment**: Assignment 7 – Life-OS: AI Wellbeing Dashboard
