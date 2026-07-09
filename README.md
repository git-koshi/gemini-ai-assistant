# Gemini AI Assistant

A clean, console-based AI assistant that connects directly to Google's Gemini API using the modern `google-genai` SDK. This tool features a continuous conversation loop and manages access tokens securely via environment variables.

## 🚀 Features
* **Live Chat Loop:** Keeps a continuous conversation open with the model in your terminal.
* **Modern Model Integration:** Connects seamlessly to `gemini-2.5-flash` for fast responses.
* **Security First:** Implements environment variable tracking to prevent raw API keys from being leaked publicly.

## 📦 Prerequisites
Install the required Google GenAI dependency before running the application:
```bash
pip install -r requirements.txt
