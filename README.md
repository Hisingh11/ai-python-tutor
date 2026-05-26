# 🐍 AI Python Tutor

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red.svg)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

A lightweight, completely free, and offline AI-powered Python Tutor built with **Streamlit** and **Ollama**. This app acts as a personal coding assistant to help students learn Python, debug code, and brainstorm project ideas securely on their local machine.

---

## ✨ Features
* **100% Free & Local:** Uses Ollama to run Large Language Models (LLMs) directly on your hardware. No API keys or subscriptions required.
* **Privacy First:** Your code and questions never leave your computer.
* **Beginner Friendly:** Instructed specifically to break down complex concepts and provide well-commented code snippets.
* **Cloud-Ready:** Can easily be adapted to run on Streamlit Community Cloud.

---

## 🛠️ Prerequisites

Before running this project, you need to have the following installed:
1. **Python 3.8+**: [Download here](https://www.python.org/downloads/)
2. **Ollama**: [Download here](https://ollama.com/) 

Once Ollama is installed, open your command prompt/terminal and pull the model we will use:
```bash
ollama pull qwen2.5-coder:1.5b
