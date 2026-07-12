# 🌌 The MULTIVERSE OF CHATBOTS: The Memory Vault

An interactive, stateful AI chatbot application built using **Streamlit** and **Google Gemini 2.5 Flash**. This project was developed as **Assignment 3** for the **MirAI Virtual Summer Internship 2026 – AI Builder Track**.

The application upgrades the chatbot from a stateless interface to a stateful one, enabling a "Memory Vault" that remembers the conversation history. It stores chats persistently, supports multiple concurrent sessions switchable via the sidebar, controls model response creativity using temperature, and provides a default general AI persona for standard human questions.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-FF4B4B?style=flat-square&logo=streamlit)
![Google Gemini](https://img.shields.io/badge/Google-Gemini%202.5%20Flash-blue?style=flat-square&logo=google)

---

## 📋 Table of Contents

* [About the Project](#-about-the-project)
* [Key Features](#-key-features)
* [Tech Stack](#-tech-stack)
* [Project Architecture & Workflow](#-project-architecture--workflow)
* [Installation & Setup](#-installation--setup)
* [How to Use](#-how-to-use)
* [Learning Outcomes](#-learning-outcomes)
* [About the Developer](#-about-the-developer)

---

## 🚀 About the Project

**The MULTIVERSE OF CHATBOTS: The Memory Vault** provides a personality-driven conversational experience. In addition to talking to unique character personas (like a hacker, Ravi Shastri, Ronaldo fan, or Donald Trump), users can converse normally with a General AI Assistant to resolve standard questions.

This assignment introduces state management in Streamlit, file-based persistence for storing conversation sessions, and managing multi-turn chat context in the Gemini API.

---

## ✨ Key Features

### 🧠 Stateful Memory Vault
Utilizes Streamlit's `st.session_state` to retain context. The app redraws the history dynamically upon every user action or script rerun.

### 💾 Persistent Memory Storage
All conversations are stored persistently in a local database file (`chat_history.json`). Your old and new chats remain saved even if you refresh your browser or restart the Streamlit server.

### 💬 Sidebar Chat History Management
- **New Chat Session**: Click the `➕ New Chat` button to immediately start a fresh conversation.
- **Clickable Session History**: Switch between different active and old chat sessions by clicking their respective buttons in the sidebar. Sessions are automatically named using the first message sent.
- **Delete Chat**: Easily remove unwanted conversations using the `🗑️ Delete Current Chat` button.

### 🎛️ Temperature Control Slider
Adjust model creativity and randomness from `0.0` (highly focused and deterministic) to `2.0` (creative and imaginative) using a slider in the sidebar.

### 🎭 Personalities & Human Q&A Handling
Choose between:
- **General AI Assistant** (Default - handles standard human queries without character constraints)
- **An expert Hacker**
- **An angry Ravi Shastri**
- **A crazy Ronaldo fan**
- **Donald Trump**

---

## 🛠 Tech Stack

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | Core Programming Language |
| Streamlit | UI & Session State Management |
| Google Gemini 2.5 Flash | AI Model |
| Google GenAI SDK | official Client Library |
| python-dotenv | Environment Variables Setup |
| JSON Storage | Local session persistence (`chat_history.json`) |

---

## 🔄 Project Architecture & Workflow

```text
User Opens App
        │
        ├──► Loads Saved Sessions from chat_history.json
        │
        ▼
Select or Create Session (Sidebar)
        │
        ├──► Sidebar lists all old/new chats as buttons
        ├──► User selects personality & temperature
        │
        ▼
Enter Message (st.chat_input)
        │
        ├──► Append user message to memory
        ├──► Update chat title if it's the first message
        ├──► Save to chat_history.json
        │
        ▼
Generate Response (Gemini API)
        │
        ├──► Feed mapped multi-turn history (user/model)
        ├──► Apply selected temperature & personality prompt
        │
        ▼
Render Reply (st.chat_message)
        │
        ├──► Append assistant message to memory
        └──► Save to chat_history.json
```

---

## 🚀 Installation & Setup

### 1. Navigate to Assignment 3
Ensure you are in the Assignment 3 directory:
```bash
cd "Assignment 3"
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install streamlit google-genai python-dotenv
```

### 4. Setup `.env` File
Create a `.env` file in the Assignment 3 root folder:
```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

### 5. Run the Application
```bash
streamlit run app.py
```

---

## 🎮 How to Use

1. **Start the Chat**: Type any message in the bottom chat input box.
2. **Review Memory**: Observe how the chat session is named automatically in the sidebar. Type subsequent questions to test the model's memory of past turns.
3. **Change Characters**: Select a character from the sidebar selectbox. The current conversation will be styled under that character persona.
4. **Tune Temperature**: Slide the temperature control to modify how creative or factual the chatbot answers.
5. **Manage Sessions**: Start a new chat session or delete an old one at any time using the sidebar buttons.

---

## 🎓 Learning Outcomes

* **Streamlit State Management**: Effectively storing data using `st.session_state` that survives script reruns.
* **File I/O Persistence**: Reading and writing structured JSON data to retain state across sessions.
* **Multi-Turn API Calls**: Implementing client-side context injection using official `google-genai` chat sessions.
* **Sidebar Layouts**: Creating highly interactive, clean navigation panels with dynamic buttons.
* **User Input Validation**: Validating inputs and automatically managing default states.

---

## 👨‍💻 About the Developer

| Field | Details |
| --- | --- |
| Name | Aman Gupta |
| Role | AI Builder Intern |
| Internship | Mirai Virtual Summer Internship 2026 |
| Assignment | Assignment 3 - The Memory Vault |
| Interests | Artificial Intelligence, Machine Learning, Streamlit, Python |

---

Developed for the **MirAI Virtual Summer Internship 2026 – AI Builder Track**.

© 2026 Aman Gupta. All rights reserved.
