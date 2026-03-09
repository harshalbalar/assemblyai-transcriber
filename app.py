import os
import mimetypes
import assemblyai as aai
import gradio as gr
from dotenv import load_dotenv

# Load the environment variables from the .env file
load_dotenv()

# Securely fetch the API key
aai.settings.api_key = os.getenv("ASSEMBLYAI_AI_KEY")

# A handy dictionary to convert language codes into readable names
LANGUAGE_MAPPING = {
    "en": "English",
    "hi": "Hindi",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "it": "Italian",
    "pt": "Portuguese",
    "nl": "Dutch",
    "ja": "Japanese",
    "ko": "Korean",
    "zh": "Chinese",
    "ru": "Russian"
}

def transcribe_media(file_path):
    if file_path is None:
        return "Unknown", "Please upload a valid audio or video file."
    
    config = aai.TranscriptionConfig(
        speech_models=["universal-3-pro", "universal-2"],
        language_detection=True,
        language_confidence_threshold=0.4
    )

    transcriber = aai.Transcriber(config=config)

    try:
        transcript = transcriber.transcribe(file_path)
        
        if transcript.status == aai.TranscriptStatus.error:
            return "Error", f"Transcription Error: {transcript.error}"
        
        # 1. Get the detected 2-letter language code
        lang_code = transcript.json_response["language_code"]
        
        # 2. Convert it to a full readable name
        detected_language = LANGUAGE_MAPPING.get(lang_code, lang_code.upper())
        
        # 3. Return BOTH the language and the transcript text
        return detected_language, transcript.text
        
    except Exception as e:
        return "Error", f"An unexpected error occurred: {str(e)}"

def update_preview(file_path):
    """Dynamically shows the correct media player based on file type."""
    if not file_path:
        # Hide both previews if the file is cleared
        return gr.update(visible=False, value=None), gr.update(visible=False, value=None)
    
    # Guess the file type (audio vs video)
    mime_type, _ = mimetypes.guess_type(file_path)
    
    if mime_type and mime_type.startswith('video'):
        # It's a video: show video player, hide audio player
        return gr.update(visible=False, value=None), gr.update(visible=True, value=file_path)
    else:
        # Default to audio: show audio player, hide video player
        return gr.update(visible=True, value=file_path), gr.update(visible=False, value=None)


# Create the Gradio web interface
with gr.Blocks(title="AssemblyAI Universal Transcriber") as demo:
    gr.Markdown("# AssemblyAI Universal Transcriber")
    gr.Markdown("Upload an audio or video file. The correct preview player will appear automatically!")
    
    with gr.Row():
        with gr.Column():
            # 1. The universal file upload zone
            file_input = gr.File(
                label="Upload Audio or Video", 
                file_types=["audio", "video"], 
                type="filepath"
            )
            
            # 2. Hidden preview players that activate dynamically
            audio_preview = gr.Audio(label="Audio Preview", visible=False, interactive=False)
            video_preview = gr.Video(label="Video Preview", visible=False, interactive=False)
            
            transcribe_btn = gr.Button("Transcribe Media", variant="primary")
        
        with gr.Column():
            # Output boxes
            lang_output = gr.Textbox(label="Detected Language", lines=1)
            text_output = gr.Textbox(label="Transcription Result", lines=10)

    # When a file is uploaded, update the preview players
    file_input.change(
        fn=update_preview,
        inputs=file_input,
        outputs=[audio_preview, video_preview]
    )

    # Link button to the transcription function
    transcribe_btn.click(
        fn=transcribe_media, 
        inputs=file_input, 
        outputs=[lang_output, text_output]
    )

if __name__ == "__main__":
    demo.launch(share=True)