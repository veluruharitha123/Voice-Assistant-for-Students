import ast
import os
import re
import subprocess
from datetime import datetime
import openai
import config
from speech import speak
from search import (
    google_search,
    open_website,
    search_wikipedia,
    search_youtube,
    wikipedia_summary,
)
from reminders import (
    add_reminder,
    delete_reminder,
    format_reminder,
    get_due_reminders,
    list_reminders,
    read_notes,
    save_note,
)


openai.api_key = config.OPENAI_API_KEY


def _matches(command: str, phrases: list[str]) -> bool:
    return any(phrase in command for phrase in phrases)


def open_application(app_name: str) -> str:
    """Open a supported desktop application."""
    command = config.APP_PATHS.get(app_name)
    if not command:
        return f"I don't know how to open {app_name}."

    try:
        if app_name == "browser":
            subprocess.Popen(command, shell=True)
        else:
            subprocess.Popen(command, shell=True)
        return f"Opening {app_name}."
    except Exception as exc:
        return f"Could not open {app_name}: {exc}"


def open_site(site_name: str) -> str:
    """Open a supported website."""
    url = config.WEBSITES.get(site_name)
    if not url:
        return f"I don't have {site_name} in my website list."

    open_website(url)
    return f"Opening {site_name}."


def open_folder(folder_name: str) -> str:
    """Open a supported folder path."""
    path = config.FOLDER_PATHS.get(folder_name)
    if not path:
        return f"I don't know how to open {folder_name}."

    try:
        if os.name == "nt":
            os.startfile(path)
        else:
            subprocess.Popen(["open", path])
        return f"Opening {folder_name}."
    except Exception as exc:
        return f"Could not open {folder_name}: {exc}"


def current_time() -> str:
    """Return the current time."""
    now = datetime.now().strftime("%I:%M %p")
    return f"The current time is {now}."


def current_date() -> str:
    """Return the current date."""
    today = datetime.now().strftime("%A, %B %d, %Y")
    return f"Today is {today}."


def current_day() -> str:
    """Return the current weekday."""
    return datetime.now().strftime("%A")


def calculate_expression(command: str) -> str:
    """Evaluate simple arithmetic expressions from the command."""
    expression = re.sub(r"(calculate|what is|what's|compute|evaluate)", "", command)
    expression = expression.strip()
    if not expression:
        return "Please provide a math expression to calculate."

    try:
        node = ast.parse(expression, mode="eval")
        allowed_nodes = (
            ast.Expression,
            ast.BinOp,
            ast.UnaryOp,
            ast.Num,
            ast.Add,
            ast.Sub,
            ast.Mult,
            ast.Div,
            ast.Pow,
            ast.USub,
            ast.UAdd,
            ast.Mod,
            ast.FloorDiv,
            ast.LParen,
            ast.RParen,
        )
    except SyntaxError:
        return "Unable to parse the expression. Please provide a valid math expression."

    try:
        result = eval(compile(node, "<string>", mode="eval"), {"__builtins__": {}}, {})
        return f"The result is {result}."
    except Exception:
        return "I could not evaluate that expression."


def simple_conversion(command: str) -> str:
    """Perform a few simple unit conversions."""
    if "kilometer" in command and "mile" in command:
        number = re.search(r"([0-9]+\.?[0-9]*)", command)
        if number:
            km = float(number.group(1))
            return f"{km} kilometers is {km * 0.621371:.2f} miles."
    if "celsius" in command and "fahrenheit" in command:
        number = re.search(r"([0-9]+\.?[0-9]*)", command)
        if number:
            c = float(number.group(1))
            f = c * 9 / 5 + 32
            return f"{c:.1f}°C is {f:.1f}°F."
    if "kilogram" in command and "pound" in command:
        number = re.search(r"([0-9]+\.?[0-9]*)", command)
        if number:
            kg = float(number.group(1))
            return f"{kg} kilograms is {kg * 2.20462:.2f} pounds."
    return "I can convert units like kilometers to miles, Celsius to Fahrenheit, or kilograms to pounds if you provide a number."


def handle_search(query: str) -> str:
    """Search using Google, YouTube, or Wikipedia."""
    if "search youtube" in query or "youtube search" in query:
        search_query = query.replace("search youtube", "").replace("youtube search", "").strip()
        return search_youtube(search_query)
    if "search wikipedia" in query or "wikipedia search" in query:
        topic = query.replace("search wikipedia", "").replace("wikipedia search", "").strip()
        return search_wikipedia(topic)
    if "search" in query:
        search_query = query.replace("search", "").replace("google", "").strip()
        return google_search(search_query)
    return "Please ask me to search Google, YouTube, or Wikipedia."


def process_reminder_command(command: str) -> str:
    """Set, view, or delete reminders from text commands."""
    if "set reminder" in command or "add reminder" in command:
        parts = re.split(r"set reminder|add reminder", command, maxsplit=1)[-1].strip()
        if " at " in parts:
            message, remind_at = parts.split(" at ", 1)
            add_reminder(message.strip(), remind_at.strip())
            return f"Reminder set for {remind_at.strip()}."
        return "Please provide the reminder details and time, for example: set reminder call mom at 5pm."

    if "view reminders" in command or "show reminders" in command or "list reminders" in command:
        reminders = list_reminders()
        if not reminders:
            return "There are no reminders."        
        return "\n".join(format_reminder(entry) for entry in reminders)

    if "delete reminder" in command or "remove reminder" in command:
        parts = command.split()
        reminder_id = next((int(token) for token in parts if token.isdigit()), None)
        if reminder_id is None:
            return "Please provide the reminder ID to delete."
        if delete_reminder(reminder_id):
            return f"Deleted reminder {reminder_id}."
        return f"Could not delete reminder {reminder_id}."

    if "due reminders" in command or "check reminders" in command:
        due = get_due_reminders()
        if not due:
            return "No reminders are due right now."
        return "\n".join(format_reminder(entry) for entry in due)

    return "I can manage reminders if you say set reminder, view reminders, or delete reminder."


def ask_openai(prompt: str) -> str:
    """Ask OpenAI for a response."""
    if not config.OPENAI_API_KEY:
        return "OpenAI API key is not configured."

    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=200,
            n=1,
            stop=None,
            temperature=0.7,
        )
        answer = response.choices[0].text.strip()
        return answer
    except Exception as exc:
        return f"OpenAI request failed: {exc}"


def process_command(command: str) -> str:
    """Process a user command and return the assistant response."""
    command = command.lower().strip()

    if _matches(command, ["open study notes", "open assignments", "open lecture notes", "study notes", "assignments", "lecture notes"]):
        return open_folder("study notes")
    if _matches(command, ["open downloads", "open documents", "open desktop", "open project folder", "open pdf files", "open pdf"]):
        key = "downloads" if "downloads" in command else "documents" if "documents" in command or "pdf" in command else "desktop" if "desktop" in command else "project folder"
        return open_folder(key)

    if _matches(command, ["open vs code", "open vscode", "launch vs code", "open code", "vscode", "vs code"]):
        return open_application("vs code")
    if _matches(command, ["open browser", "start browser", "open chrome", "browser", "chrome"]):
        return open_application("browser")
    if _matches(command, ["open calculator", "launch calculator", "calculator"]):
        return open_application("calculator")
    if _matches(command, ["open notepad", "launch notepad", "notepad"]):
        return open_application("notepad")
    if _matches(command, ["open file explorer", "explorer", "file explorer"]):
        return open_application("file explorer")
    if _matches(command, ["open command prompt", "launch cmd", "command prompt", "cmd"]):
        return open_application("command prompt")

    for site in config.WEBSITES:
        if site in command:
            return open_site(site)

    if _matches(command, ["search google", "google search", "find on google", "look up", "search for"]):
        return handle_search(command)
    if _matches(command, ["search youtube", "youtube search", "find youtube"]):
        return handle_search(command)
    if _matches(command, ["search wikipedia", "wikipedia search"]):
        return handle_search(command)

    if _matches(command, ["set reminder", "add reminder", "remind me", "create reminder"]):
        return process_reminder_command(command)
    if _matches(command, ["view reminders", "show reminders", "list reminders", "see reminders"]):
        return process_reminder_command(command)
    if _matches(command, ["delete reminder", "remove reminder"]):
        return process_reminder_command(command)
    if _matches(command, ["due reminders", "check reminders", "reminders due"]):
        return process_reminder_command(command)

    if _matches(command, ["current time", "what time", "time now", "tell me the time"]):
        return current_time()
    if _matches(command, ["today's date", "what is the date", "current date", "tell me the date"]):
        return current_date()
    if _matches(command, ["what day is it", "today is", "tell me the day", "current day"]):
        return current_day()

    if _matches(command, ["take note", "save note", "write note", "note this"]):
        note_text = re.sub(r"^(take note|save note|write note|note this)", "", command).strip(" :-")
        if note_text:
            save_note(note_text)
            return "Your note has been saved."
        return "Please tell me what note you want to save."
    if _matches(command, ["read notes", "view notes", "show notes", "list notes"]):
        notes = read_notes()
        if not notes:
            return "No saved notes were found."
        return "\n".join(f"{idx}: {content}" for idx, content, _ in notes)

    if _matches(command, ["explain topic", "explain", "summarize", "solve coding doubts", "generate python code", "debug code", "solve sql queries", "explain machine learning", "explain data science", "explain programming concepts", "solve sql"]):
        return ask_openai(command)

    if _matches(command, ["weather update", "weather report", "weather", "news headlines", "news", "motivational quote", "quote", "joke"]):
        if _matches(command, ["weather", "weather update", "weather report"]):
            return open_site("weather")
        if _matches(command, ["news headlines", "news"]):
            return open_site("news")
        if _matches(command, ["motivational quote", "quote"]):
            return "Keep going — every step counts toward your goals!"
        if _matches(command, ["joke", "tell me a joke"]):
            return "Why did the computer show up late to work? Because it had a hard drive!"

    if _matches(command, ["calculate", "what is", "compute", "evaluate"]):
        return calculate_expression(command)
    if _matches(command, ["convert", "unit conversion"]):
        return simple_conversion(command)

    if _matches(command, ["open downloads", "open documents", "open desktop", "open project folder", "open pdf"]):
        if "downloads" in command:
            return open_folder("downloads")
        if "documents" in command:
            return open_folder("documents")
        if "desktop" in command:
            return open_folder("desktop")
        if "project folder" in command:
            return open_folder("project folder")
        if "pdf" in command:
            return open_folder("pdf files")

    if _matches(command, ["open study notes", "open assignments", "open lecture notes"]):
        return open_folder("study notes")

    if "explain" in command or "summarize" in command or "solve" in command:
        return ask_openai(command)

    return "I did not understand that command. Please try again or type a clear command."
