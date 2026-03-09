# AssemblyAI Universal Transcriber

**🔴 Live Demo:** [Try the application on Hugging Face Spaces here!](https://huggingface.co/spaces/Harshalbalar/Universal-Transcriber)

A dynamic Gradio web application that transcribes both audio and video files using AssemblyAI's Universal models. It automatically detects the language and displays the appropriate media player preview based on your upload.

## Features
* **Universal Uploads:** Accepts both audio and video formats.
* **Smart Previews:** Automatically switches between audio and video players.
* **Language Detection:** Identifies the spoken language and translates the code to readable text.
* **High-Accuracy Transcription:** Powered by AssemblyAI (`universal-3-pro` / `universal-2`).

## Installation
1. Clone this repository.
2. Install the required dependencies:
   `pip install -r requirements.txt`
3. Create a `.env` file in the root directory and add your AssemblyAI API key:
   `ASSEMBLYAI_AI_KEY=your_api_key_here`

## Usage
Run the application using Python:
`python app.py`

The Gradio interface will launch locally in your web browser.