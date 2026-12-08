# AI Image Studio – Text-to-Image Generation using Stability AI

## Project Overview

AI Image Studio is a Generative AI application that creates images from text descriptions using the Stability AI API.

Users can enter a text prompt, enhance it, customize the enhanced prompt, select an image style and aspect ratio, and generate images through an interactive Gradio interface.

## Features

- Text-to-Image Generation
- Prompt Enhancement
- Editable Enhanced Prompts
- Negative Prompt Support
- Multiple Image Styles
- Multiple Aspect Ratios
- Automatic Image Saving
- Image Gallery
- Generation History

## Technologies Used

- Python
- Generative AI
- Stability AI API
- Gradio
- Requests
- Python-dotenv
- JSON

## Project Structure

```text
AI Image Studio/
│
├── generated_images/
├── .env
├── .gitignore
├── app.py
├── history.json
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/johnteja20-afk/AI-Image-Studio.git
cd AI-Image-Studio
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project folder:

```text
STABILITY_API_KEY=your_actual_api_key
```

Replace the placeholder with your own Stability AI API key.

Never upload your API key to GitHub.

### 6. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in the terminal.

## How It Works

1. The user enters an image description.
2. Python enhances the prompt using predefined instructions.
3. The user can edit the enhanced prompt.
4. The application sends the prompt to the Stability AI API.
5. The API generates an image.
6. Python saves the generated image.
7. The application updates the image gallery and generation history.

## GenAI Concepts Demonstrated

- Generative AI
- Text-to-Image Generation
- Prompt Engineering
- Negative Prompting
- Model Inference
- API Integration
- Interactive AI Applications

## Future Improvements

- LLM-based prompt enhancement
- Download generated images
- More image-generation controls
- Improved image gallery management
- Deployment as a public web application

## Author

Developed as a practical Generative AI learning project using Python and Stability AI.