
import os
import uuid
import json
import requests
import gradio as gr

from datetime import datetime
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("STABILITY_API_KEY")

API_URL = (
    "https://api.stability.ai/v2beta/"
    "stable-image/generate/core"
)

IMAGE_FOLDER = "generated_images"
HISTORY_FILE = "history.json"


# Create folders if they don't exist
os.makedirs(IMAGE_FOLDER, exist_ok=True)


# Load previous history
def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


# Save generation history
def save_history(record):

    history = load_history()

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


# Create gallery data
def get_gallery():

    history = load_history()

    gallery_items = []

    for record in reversed(history):

        image_path = record["image_path"]

        if os.path.exists(image_path):

            caption = (
                f"{record['prompt']} | "
                f"{record['style']} | "
                f"{record['aspect_ratio']}"
            )

            gallery_items.append(
                (image_path, caption)
            )

    return gallery_items


# Generate image
def generate_image(
    prompt,
    negative_prompt,
    style,
    aspect_ratio
):

    if not API_KEY:
        raise gr.Error("Stability AI API key not found.")

    if not prompt or not prompt.strip():
        raise gr.Error("Please enter an image prompt.")

    final_prompt = f"{prompt.strip()}, {style}"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "image/*"
    }

    data = {
        "prompt": final_prompt,
        "negative_prompt": negative_prompt or "",
        "aspect_ratio": aspect_ratio,
        "output_format": "png"
    }

    try:

        response = requests.post(
            API_URL,
            headers=headers,
            files={"none": (None, "")},
            data=data,
            timeout=180
        )

        if response.status_code != 200:
            raise gr.Error(
                f"API Error {response.status_code}: "
                f"{response.text[:500]}"
            )

        filename = f"image_{uuid.uuid4().hex[:8]}.png"

        image_path = os.path.join(
            IMAGE_FOLDER,
            filename
        )

        # Save image
        with open(image_path, "wb") as file:
            file.write(response.content)

        # Create history record
        record = {
            "prompt": prompt,
            "negative_prompt": negative_prompt,
            "style": style,
            "aspect_ratio": aspect_ratio,
            "image_path": image_path,
            "created_at": datetime.now().isoformat()
        }

        # Save history
        save_history(record)

        # Return generated image and updated gallery
        return image_path, get_gallery()

    except requests.RequestException as error:
        raise gr.Error(f"Connection error: {error}")


# Build Gradio interface
with gr.Blocks(title="AI Image Studio") as app:

    gr.Markdown("# AI Image Studio")

    gr.Markdown(
        "Generate images using Stability AI."
    )

    with gr.Tab("Generate Image"):

        prompt = gr.Textbox(
            label="Image Prompt",
            placeholder="A beautiful futuristic city...",
            lines=3
        )

        negative_prompt = gr.Textbox(
            label="Negative Prompt",
            placeholder="Blurry, low quality..."
        )

        style = gr.Dropdown(
            choices=[
                "Photorealistic",
                "Cinematic",
                "Anime",
                "Digital Art",
                "Oil Painting",
                "3D Render"
            ],
            value="Photorealistic",
            label="Choose Image Style"
        )

        aspect_ratio = gr.Dropdown(
            choices=[
                "1:1",
                "16:9",
                "9:16",
                "4:5",
                "5:4",
                "3:2",
                "2:3",
                "21:9"
            ],
            value="1:1",
            label="Choose Aspect Ratio"
        )

        generate_button = gr.Button(
            "Generate Image",
            variant="primary"
        )

        output = gr.Image(
            label="Generated Image",
            type="filepath"
        )

    with gr.Tab("Image Gallery"):

        gallery = gr.Gallery(
            label="Previous Generations",
            columns=3,
            height="auto"
        )

    generate_button.click(
        fn=generate_image,
        inputs=[
            prompt,
            negative_prompt,
            style,
            aspect_ratio
        ],
        outputs=[
            output,
            gallery
        ]
    )

    # Load previous images when application starts
    app.load(
        fn=get_gallery,
        inputs=None,
        outputs=gallery
    )


if __name__ == "__main__":
    app.launch()

