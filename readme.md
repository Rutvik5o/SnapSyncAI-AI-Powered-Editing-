# SnapSynac AI 📸 + 🗣️ = 🎞️

SnapSynac AI is a powerful and user-friendly tool that automatically transforms a collection of your images and a script into a dynamic video reel. It uses advanced text-to-speech technology to create a voiceover and intelligently syncs it with your pictures to produce a seamless video, ready for sharing.



---

## ✨ Features

-   **Easy to Use**: Simple web interface to upload images and input text.
-   **Text-to-Speech**: Leverages high-quality AI voices (via ElevenLabs) to convert your script into natural-sounding audio.
-   **Automated Video Creation**: Intelligently combines the generated audio and your images into a single MP4 video file.
-   **Custom Content**: Create unique video reels for social media, presentations, or personal memories.
-   **Downloadable Output**: Directly download the final video to your device.

---

## ⚙️ Tech Stack

-   **Frontend:** HTML, CSS, JavaScript
-   **Backend:** Python
-   **AI & ML:** ElevenLabs / Text-to-Speech API
-   **Video Processing:** MoviePy / FFmpeg
-   **Version Control:** Git & GitHub

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

Make sure you have the following installed:
-   [Python 3.8+](https://www.python.org/downloads/)
-   [Git](https://git-scm.com/)
-   [FFmpeg](https://ffmpeg.org/download.html) (MoviePy requires this for video processing. Make sure it's installed and accessible in your system's PATH.)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/snapsynac-ai.git](https://github.com/your-username/snapsynac-ai.git)
    cd snapsynac-ai
    ```

2.  **Set up the Backend:**
    ```bash
    # Navigate to the backend directory
    cd backend

    # Create and activate a virtual environment
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

    # Install the required Python packages
    pip install -r requirements.txt
    ```

3.  **Configure Environment Variables:**
    -   Create a file named `.env` in the `backend` directory.
    -   Add your API keys and any other configuration variables. For example:
        ```env
        ELEVENLABS_API_KEY="your_elevenlabs_api_key_here"
        ```

---

## 🖥️ Usage

1.  **Run the Backend Server:**
    -   From the `backend` directory, start the application:
        ```bash
        python app.py
        ```

2.  **Open the Frontend:**
    -   Open your web browser and navigate to `http://127.0.0.1:5000` (or the port specified in your backend).

3.  **Create Your Reel:**
    -   Upload the images you want to include.
    -   Type or paste your text script into the text area.
    -   Click the "Generate Reel" button.
    -   Wait for the processing to complete, and your download will begin automatically!

---

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` file for more information.

---

## 🙏 Acknowledgements

-   [ElevenLabs](https://elevenlabs.io/) for the powerful TTS API.
-   [MoviePy](https://zulko.github.io/moviepy/) for simplifying video editing in Python.
-   [FFmpeg](https://ffmpeg.org/) for being the backbone of video processing.