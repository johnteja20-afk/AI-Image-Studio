
import os
import json
import requests
import gradio as gr

from datetime import datetime
from dotenv import load_dotenv


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

API_KEY = os.getenv("STABILITY_API_KEY")

API_URL = "https://api.stability.ai/v2beta/stable-image/generate/core"


# ==========================================
# 2. PROJECT FOLDERS AND FILES
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

IMAGE_FOLDER = os.path.join(BASE_DIR, "generated_images")
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")

os.makedirs(IMAGE_FOLDER, exist_ok=True)


# ==========================================
# 3. IMAGE GENERATION OPTIONS
# ==========================================

STYLES = [
    "Digital Art",
    "Photographic",
    "Cinematic",
    "Anime",
    "Fantasy Art",
    "3D Model"
]

ASPECT_RATIOS = [
    "1:1",
    "16:9",
    "9:16",
    "4:3",
    "3:2",
    "2:3"
]


# ==========================================
# 4. PROMPT ENHANCEMENT
# ==========================================

def enhance_prompt(prompt, style):

    if not prompt or not prompt.strip():
        return ""

    prompt = prompt.strip()

    enhanced_prompt = (
        f"A highly detailed image of {prompt}, "
        f"{style} style, professional composition, "
        "beautiful lighting, rich details, "
        "high quality, visually appealing."
    )

    return enhanced_prompt


# ==========================================
# 5. LOAD IMAGE GENERATION HISTORY
# ==========================================

def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

        if isinstance(history, list):
            return history

        return []

    except (json.JSONDecodeError, OSError):
        return []


# ==========================================
# 6. SAVE IMAGE GENERATION HISTORY
# ==========================================

def save_history(record):

    history = load_history()

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:

        json.dump(
            history,
            file,
            indent=4
        )


# ==========================================
# 7. DISPLAY IMAGE GALLERY
# ==========================================

def get_gallery():

    history = load_history()

    gallery_images = []

    for record in reversed(history):

        image_path = record.get("image_path")

        if image_path and os.path.exists(image_path):

            caption = record.get(
                "prompt",
                "Generated Image"
            )

            gallery_images.append(
                (image_path, caption)
            )

    return gallery_images


# ==========================================
# 8. GENERATE IMAGE USING STABILITY AI
# ==========================================

def generate_image(
    prompt,
    negative_prompt,
    style,
    aspect_ratio
):

    if not API_KEY:

        return (
            None,
            "ERROR: API key not found. Check your .env file.",
            get_gallery()
        )

    if not prompt or not prompt.strip():

        return (
            None,
            "Please enter an image description.",
            get_gallery()
        )

    try:

        # Enhance the original prompt
        final_prompt = enhance_prompt(prompt, style)

        # Prepare API headers
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Accept": "image/*"
        }

        # Prepare API data
        data = {
            "prompt": final_prompt,
            "negative_prompt": (negative_prompt or "").strip(),
            "aspect_ratio": aspect_ratio,
            "output_format": "png"
        }

        print("Sending request to Stability AI...")

        # Send request to Stability AI
        response = requests.post(
            API_URL,
            headers=headers,
            files={"none": (None, "")},
            data=data,
            timeout=180
        )

        # Check API response
        if response.status_code != 200:

            error_message = (
                f"API Error {response.status_code}: "
                f"{response.text[:1000]}"
            )

            print(error_message)

            return (
                None,
                error_message,
                get_gallery()
            )

        # Create unique image filename
        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        image_path = os.path.join(
            IMAGE_FOLDER,
            f"generated_{timestamp}.png"
        )

        # Save generated image
        with open(image_path, "wb") as image_file:
            image_file.write(response.content)

        # Prepare history record
        record = {
            "prompt": prompt,
            "enhanced_prompt": final_prompt,
            "negative_prompt": negative_prompt or "",
            "style": style,
            "aspect_ratio": aspect_ratio,
            "image_path": image_path,
            "created_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        # Save generation history
        save_history(record)

        print("Image generated successfully!")

        # Return all three outputs
        return (
            image_path,
            final_prompt,
            get_gallery()
        )

    except requests.exceptions.Timeout:

        return (
            None,
            "Request timed out. Please try again.",
            get_gallery()
        )

    except requests.exceptions.RequestException as error:

        return (
            None,
            f"Network error: {str(error)}",
            get_gallery()
        )

    except (OSError, ValueError) as error:

        return (
            None,
            f"Application error: {str(error)}",
            get_gallery()
        )


# ==========================================
# 9. CREATE GRADIO APPLICATION
# ==========================================

with gr.Blocks(title="AI Image Studio") as demo:

    gr.Markdown(
        """
        # AI Image Studio

        ### Generate creative images using Generative AI

        Enter a text prompt, enhance it and generate images
        using Stability AI.
        """
    )

    # ======================================
    # TAB 1: IMAGE GALLERY
    # ======================================

    with gr.Tab("Image Gallery"):

        gr.Markdown(
            "## Your Previously Generated Images"
        )

        gallery = gr.Gallery(
            label="Generated Images",
            columns=3,
            height=400
        )

        refresh_button = gr.Button(
            "Refresh Gallery"
        )

        refresh_button.click(
            fn=get_gallery,
            inputs=None,
            outputs=gallery
        )

    # ======================================
    # TAB 2: IMAGE GENERATION
    # ======================================

    with gr.Tab("Generate Image"):

        with gr.Row():

            # LEFT COLUMN
            with gr.Column():

                prompt_input = gr.Textbox(
                    label="Enter Your Image Prompt",
                    placeholder="Example: A futuristic city at sunset",
                    lines=3
                )

                negative_prompt_input = gr.Textbox(
                    label="Negative Prompt",
                    placeholder="Example: blurry, low quality, distorted",
                    lines=2
                )

                style_dropdown = gr.Dropdown(
                    choices=STYLES,
                    value="Digital Art",
                    label="Select Image Style"
                )

                aspect_ratio_dropdown = gr.Dropdown(
                    choices=ASPECT_RATIOS,
                    value="1:1",
                    label="Select Aspect Ratio"
                )

                enhance_button = gr.Button(
                    "Enhance Prompt",
                    variant="secondary"
                )

                generate_button = gr.Button(
                    "Generate Image",
                    variant="primary"
                )

            # RIGHT COLUMN
            with gr.Column():

                enhanced_prompt_output = gr.Textbox(
                    label="Enhanced Prompt Preview",
                    lines=6,
                    interactive=False
                )

                image_output = gr.Image(
                    label="Generated Image",
                    type="filepath"
                )

        # Enhance prompt button
        enhance_button.click(
            fn=enhance_prompt,
            inputs=[
                prompt_input,
                style_dropdown
            ],
            outputs=enhanced_prompt_output
        )

        # Generate image button
        generate_button.click(
            fn=generate_image,
            inputs=[
                prompt_input,
                negative_prompt_input,
                style_dropdown,
                aspect_ratio_dropdown
            ],
            outputs=[
                image_output,
                enhanced_prompt_output,
                gallery
            ]
        )

    # Load previous images when application starts
    demo.load(
        fn=get_gallery,
        inputs=None,
        outputs=gallery
    )


# ==========================================
# 10. LAUNCH APPLICATION
# ==========================================

if __name__ == "__main__":

    demo.launch()
