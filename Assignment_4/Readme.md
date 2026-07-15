# 🎨 The AI Image Studio: The Masterpiece Creator

An interactive, state-of-the-art AI image generation application built using **Streamlit** and the **Pollinations AI API**. Developed as **Assignment 4** for the **MirAI Virtual Summer Internship 2026 – AI Builder Track**.

The application allows users to generate custom-styled, high-resolution AI images with adjustable dimensions, background prompt enhancement keywords, and instant randomized prompts for creative inspiration.

<p align="center">
  <a href="https://drive.google.com/file/d/1ahPhm493ZpyE08_L8AYIMtQnYqvx4Nhp/view?usp=sharing" target="_blank">
    <img src="https://img.shields.io/badge/🚀%20Launch%20Live%20Demo-Streamlit%20Cloud-FF4B4B?style=for-the-badge&logo=streamlit" alt="Live Demo">
  </a>
</p>

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-FF4B4B?style=flat-square&logo=streamlit)
![Pollinations AI](https://img.shields.io/badge/API-Pollinations%20AI-blueviolet?style=flat-square)

---

## 📋 Table of Contents

- [About the Project](#-about-the-project)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Project Architecture & Workflow](#-project-architecture--workflow)
- [Installation & Setup](#-installation--setup)
- [How to Use](#-how-to-use)
- [Learning Outcomes](#-learning-outcomes)
- [About the Developer](#-about-the-developer)

---

## 🚀 About the Project

**The AI Image Studio** is a creative tool built to fulfill Assignment 4 of the MirAI Virtual Summer Internship. It leverages the public Pollinations AI image generation server to convert text prompts into rich visual assets.

In this upgrade phase, we resolved critical bugs in the prototype (such as resolution sliders not communicating with the API and generic download extensions) and added key usability features like dynamic image caching and a professional dark-themed glassmorphic user interface.

---

## ✨ Key Features

### 🖼️ Real-Time Resolution Sliders
Allows users to adjust the image width and height dynamically using Streamlit sliders (from `256px` to `1024px`). The dimensions are successfully injected into the API query parameters.

### ⚡ Robust URL & Special Character Encoding
Uses `urllib.parse.quote` to sanitize user inputs, enabling prompts containing spaces, question marks, commas, and ampersands to process reliably without breaking the HTTP path.

### ✨ "Magic Enhance" Prompt Boosting
Enables a sidebar checkbox that silently appends professional, high-end modifiers (`masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render`) to the user's base prompt to ensure high-fidelity image outputs.

### 🎲 "Surprise Me!" Prompt Injector
A randomized selection system pulling from a repository of 5 highly creative preset prompts (e.g. *"An astronaut riding a horse on Mars"*), immediately triggering the generator.

### 💾 Stateful Image Persistence
Uses `st.session_state` to store the generated image bytes, prompt, and style. This prevents the output from disappearing when the user downloads the image or interacts with sidebar widgets.

### 📤 Dynamic File Downloader
Exports generated files in high-quality `.png` formats with clean, style-specific dynamic file names (e.g. `fantasy_image.png`).

---

## 🛠 Tech Stack

| Technology | Purpose | Key Feature Utilized |
| --- | --- | --- |
| **Python 3.10+** | Core Programming Language | String manipulation, urllib encoding, random choices |
| **Streamlit** | UI & State Management | Session state, layout columns, custom injected CSS |
| **Pollinations AI API** | Generative AI Image Engine | Dynamic endpoint query structure |
| **Requests** | HTTP Communication | Fetching binary image streams |

---

## 🔄 Project Architecture & Workflow

```text
User Opens Application
        │
        ├──► Render layout & inject custom CSS styling
        ├──► Initialize session state fields
        ▼
Configure Settings (Sidebar)
        │
        ├──► Select style (Realistic, Anime, Sci-Fi, etc.)
        ├──► Adjust Width & Height (256px - 1024px)
        └──► Toggle "Magic Enhance" (Injects premium boost words)
        ▼
Enter Prompt & Trigger Action
        │
        ├───► Click "Generate Image" ──► Send Custom Prompt
        │                                      │
        └───► Click "Surprise Me!"  ──► Choose & Send Random Prompt
                                               │
                                               ▼
                                      Sanitize with urllib
                                               │
                                               ▼
                                  HTTP GET to Pollinations AI
                                               │
                                               ▼
                                      Image Bytes Returned
                                               │
                                               ▼
                                  Store in st.session_state
                                               │
                                               ▼
                                     Display Image Preview
                                               │
                                               ▼
                                 📥 Download as [style]_image.png
```

---

## 🚀 Installation & Setup

Follow these steps to run the AI Image Studio on your local machine:

### 1. Clone the Workspace
Ensure you are in the workspace root directory:
```bash
cd Assignment_4
```

### 2. Set Up Virtual Environment (Optional but Recommended)
```bash
# Create environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install streamlit requests
```

### 4. Run the Streamlit Application
```bash
streamlit run app.py
```

---

## 🎓 Learning Outcomes

- **Dynamic API Integrations**: Mastered building structured API queries with query parameters (`?width=...&height=...`) and sanitizing request paths using Python's `urllib` package.
- **State Preservation in Streamlit**: Implemented custom session state management to control Streamlit's reactive rendering model, ensuring smooth and persistent user actions.
- **Prompt Engineering**: Engineered prompt expansions based on boolean toggles to enhance AI generation results programmatically.
- **Custom UI Styling**: Injected tailored HTML and CSS templates within Streamlit to deliver custom typography, gradients, glassmorphism, and responsive column layouts.
