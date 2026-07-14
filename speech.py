import speech_recognition as sr
import pyttsx3


def get_tts_engine():
    """Create and return a singleton pyttsx3 engine instance."""
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1.0)
    return engine


def speak(text: str, engine) -> None:
    """Convert text to speech using the provided engine.

    If the engine is already running, handle the RuntimeError and continue
    without interrupting the Streamlit UI.
    """
    try:
        engine.say(text)
        engine.runAndWait()
    except RuntimeError:
        # Engine is already processing audio or Streamlit reran while speaking.
        pass
    except Exception:
        # Keep the app running even if TTS fails.
        pass


def listen(timeout: int = 5, phrase_time_limit: int = 8) -> tuple[str | None, str | None]:
    """Listen to the user's voice and return recognized text plus an error message.

    Returns:
        tuple[str | None, str | None]: (recognized_text, error_message)
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.8)

        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except sr.WaitTimeoutError:
            return None, "Listening timed out."
        except Exception as exc:
            return None, f"Speech recognition failed: {exc}"

    try:
        command = recognizer.recognize_google(audio)
        return command.lower(), None
    except sr.UnknownValueError:
        return None, "Could not understand audio."
    except sr.RequestError:
        return None, "Speech recognition service unavailable."
    except Exception as exc:
        return None, f"Speech recognition failed: {exc}"
