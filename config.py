import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

APP_PATHS = {
    "vs code": "code",
    "browser": "start chrome",
    "calculator": "calc",
    "notepad": "notepad",
    "file explorer": "explorer",
    "command prompt": "cmd"
}

WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "nptel": "https://nptel.ac.in",
    "github": "https://github.com",
    "chatgpt": "https://chat.openai.com",
    "linkedin": "https://www.linkedin.com",
    "coursera": "https://www.coursera.org",
    "geeksforgeeks": "https://www.geeksforgeeks.org",
    "stack overflow": "https://stackoverflow.com",
    "news": "https://news.google.com",
    "weather": "https://www.weather.com"
}

FOLDER_PATHS = {
    "study notes": os.path.join(os.path.expanduser("~"), "Documents"),
    "assignments": os.path.join(os.path.expanduser("~"), "Documents"),
    "lecture notes": os.path.join(os.path.expanduser("~"), "Documents"),
    "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents": os.path.join(os.path.expanduser("~"), "Documents"),
    "desktop": os.path.join(os.path.expanduser("~"), "Desktop"),
    "project folder": os.path.abspath("."),
    "pdf files": os.path.join(os.path.expanduser("~"), "Documents")
}
