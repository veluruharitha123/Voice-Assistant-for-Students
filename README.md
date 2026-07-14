# AI-Based Voice Assistant for Students

A Python-based AI Voice Assistant that helps students perform academic tasks using voice commands.

## Features

- Voice input using `SpeechRecognition`
- Voice output using `pyttsx3`
- Open applications: VS Code, browser, calculator
- Open websites: Google, YouTube, NPTEL, GitHub, ChatGPT
- Search topics on Google and Wikipedia
- Answer academic and general questions
- Tell the current date and time
- Set, view, and delete reminders using SQLite
- Optional OpenAI chatbot integration
- Simple UI using Streamlit

## Installation

1. Create a virtual environment:

```bash
python -m venv venv
```

2. Activate the environment:

- Windows:

```powershell
venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
streamlit run app.py
```

## Project Structure

```
VoiceAssistant/
├── app.py
├── assistant.py
├── speech.py
├── reminders.py
├── search.py
├── config.py
├── requirements.txt
├── README.md
├── database/
├── assets/
└── templates/
```

## Usage

- Use the Streamlit interface to start listening or type commands.
- Use voice commands like "open VS Code", "search Python", "set reminder for tomorrow", or "what is the time".
- Reminders are stored in an SQLite database.

## Notes

- Ensure your microphone is connected and working.
- PyAudio may require extra installation steps on some systems.
- For OpenAI features, set `OPENAI_API_KEY` in your environment.
