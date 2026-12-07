# AI Image Studio – Text-to-Image Generation using Stability AI

## Project Overview

AI Image Studio is a Generative AI application that creates images from text descriptions using the Stability AI API.

Users can enter a text prompt, choose an image style, provide a negative prompt, and select an aspect ratio to generate images.

## Features

- Text-to-image generation
- Negative prompt support
- Multiple image styles
- Multiple aspect ratios
- Image gallery
- Generation history
- Interactive Gradio interface
- Cloud-based image generation using Stability AI

## Technologies Used

- Python
- Stability AI API
- Gradio
- Requests
- Python-dotenv
- JSON
- Pillow

## Project Structure

```text
AI-Image-Studio/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── history.json
```

## Installation

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:

```bash
cd AI-Image-Studio
```

3. Create a virtual environment:

```bash
py -3.12 -m venv .venv
```

4. Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## API Configuration

Create a `.env` file in the project directory:

```text
STABILITY_API_KEY=your_api_key_here
```

Get your API key from the Stability AI platform.

Never upload your `.env` file to GitHub.

## Run the Application

```bash
python app.py
```

Open the local Gradio URL displayed in the terminal.

## Concepts Learned

- Generative AI
- Diffusion Models
- Text Conditioning
- Prompt Engineering
- Negative Prompting
- API Integration
- Environment Variables
- Image Processing
- Gradio Application Development

## Future Improvements

- Download generated images
- Add image-generation settings
- Add more image styles
- Improve generation history
- Add image-to-image generation

## Author

Developed as a practical Generative AI learning project.