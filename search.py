import webbrowser
import wikipedia


def open_website(url: str) -> None:
    """Open a website in the default browser."""
    webbrowser.open(url, new=2)


def google_search(query: str) -> str:
    """Search Google for a query."""
    query = query.strip()
    if not query:
        return "Please provide a search query."

    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    open_website(url)
    return f"Searching Google for {query}."


def search_youtube(query: str) -> str:
    """Search YouTube for a query."""
    query = query.strip()
    if not query:
        return "Please provide a YouTube search query."

    url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
    open_website(url)
    return f"Searching YouTube for {query}."


def search_wikipedia(topic: str) -> str:
    """Search Wikipedia for a topic."""
    topic = topic.strip()
    if not topic:
        return "Please provide a Wikipedia search topic."

    url = f"https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}"
    open_website(url)
    return f"Searching Wikipedia for {topic}."


def wikipedia_summary(topic: str) -> str:
    """Fetch a summary from Wikipedia."""
    topic = topic.strip()
    if not topic:
        return "Please specify a topic to summarize from Wikipedia."

    try:
        summary = wikipedia.summary(topic, sentences=2)
        return summary
    except wikipedia.DisambiguationError:
        return f"Multiple pages found for {topic}. Please be more specific."
    except wikipedia.PageError:
        return f"No Wikipedia page found for {topic}."
    except Exception:
        return "I could not fetch the Wikipedia summary right now."
