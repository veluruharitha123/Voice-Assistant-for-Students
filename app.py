import streamlit as st
from assistant import process_command
from speech import listen, speak, get_tts_engine


def main() -> None:
    st.set_page_config(page_title="Student Voice Assistant", page_icon=":robot_face:")
    st.title("AI-Based Voice Assistant for Students")
    st.write("Use voice or text commands to perform academic tasks and manage reminders.")

    if "tts_engine" not in st.session_state:
        st.session_state.tts_engine = get_tts_engine()

    command = st.text_input("Type your command:", key="command_input")
    listen_button = st.button("🎤 Start Listening")

    if listen_button:
        with st.spinner("Listening for your voice..."):
            recognized_text, error_message = listen()

        if error_message is not None:
            st.error(error_message)
        elif recognized_text is not None:
            st.success(f"You said: {recognized_text}")
            response = process_command(recognized_text)
            st.info(response)
            speak(response, engine=st.session_state.tts_engine)
        else:
            st.error("No voice detected. Please try again.")

    if command:
        response = process_command(command)
        st.write(response)
        speak(response, engine=st.session_state.tts_engine)

    st.markdown("---")
    st.subheader("Supported commands")
    st.write(
        "Open VS Code, browser, calculator; open Google, YouTube, NPTEL, GitHub, ChatGPT; search topics; set/view/delete reminders; ask academic questions."
    )


if __name__ == "__main__":
    main()
