import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="Voice to Text Agent", page_icon="🎙️")

st.title("🎙️ Voice to Text Agent")
st.write("Upload your audio and convert speech into text.")

audio_file = st.file_uploader(
    "Upload Audio File",
    type=["mp3", "wav", "m4a", "ogg", "flac"]
)

if audio_file:
    st.success("Audio uploaded successfully!")
    st.audio(audio_file)

    if st.button("Convert", type="primary"):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key or api_key == "your_key_here":
            st.error("Please add your Groq API key in the .env file.")
        else:
            try:
                with st.spinner("Converting audio to text..."):
                    client = Groq(api_key=api_key)

                    result = client.audio.transcriptions.create(
                        file=(audio_file.name, audio_file.getvalue()),
                        model="whisper-large-v3",
                        response_format="text"
                    )

                st.success("Conversion successful!")
                st.subheader("Converted Text")
                st.text_area("Your Text", value=str(result), height=250)

                st.download_button(
                    "Download Text",
                    data=str(result),
                    file_name="converted_text.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Error: {e}")