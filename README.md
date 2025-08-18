# 💬 ChatAI — LangChain × Streamlit Conversational App

A lightweight, customizable chat interface built using **LangChain** and **Streamlit**, allowing users to interact with LLMs through OpenRouter in real-time.  
The app supports context-aware conversations, dynamic system prompts, streaming responses, and transcript export — all wrapped in a clean web UI.

---

## 🚀 Features

| Capability                    | Description                                                                 |
|-----------------------------|-----------------------------------------------------------------------------|
| 🔗 LangChain integration     | Uses PromptTemplate → ChatOpenAI (OpenRouter) → OutputParser chain         |
| 🧠 Context-aware responses   | Sends **full chat history** to maintain conversational memory              |
| 🪄 Custom system prompts     | User can change assistant behavior anytime via sidebar                     |
| ⚡ Real-time streaming       | Token-by-token model responses with STOP interrupt support                 |
| 🖼️ Streamlit UI             | Fast & beautiful frontend with chat bubbles and config panel               |
| 📄 Export conversation       | Download full transcript as a `.txt` file                                  |

---

## 📦 Tech Stack

- **LangChain** → LLM orchestration (prompt templates, chains, etc.)
- **Streamlit** → Frontend & state handling
- **OpenRouter API** → Connection to Mistral / DeepSeek / Claude models
- **Python 3.9+**

---

## 🛠️ Setup Instructions

1. **Clone the repo**

```bash
git clone https://github.com/your-user-name/your-repo-name.git
cd your-repo-name

