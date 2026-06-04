import io
import textwrap

import requests
import streamlit as st
from PIL import Image, ImageDraw


MODEL_NAME = "nvidia/Cosmos3-Super-Text2Image"
API_URL = f"https://api-inference.huggingface.co/models/{MODEL_NAME}"
GITHUB_REPO_URL = "https://github.com/HarryWhite-TW/hw3-cosmos-text2image"
STREAMLIT_DEMO_URL = (
    "https://hw3-cosmos-text2image-pwhobrcgb9z79ob6zg7h8s.streamlit.app"
)


def get_secret_token():
    """Read HF_TOKEN from Streamlit secrets if it exists."""
    try:
        return st.secrets.get("HF_TOKEN", None)
    except Exception:
        return None


def make_full_prompt(prompt, style, aspect_ratio):
    style_text = {
        "Realistic": "realistic photo, natural lighting, detailed, high quality",
        "Anime": "anime style, clean line art, colorful, polished illustration",
        "Digital Art": "digital art, vibrant colors, detailed concept art",
        "Cinematic": "cinematic lighting, dramatic composition, high detail",
        "No extra style": "clear, detailed image",
    }
    ratio_text = {
        "Square 1:1": "square composition",
        "Portrait 9:16": "vertical portrait composition",
        "Landscape 16:9": "wide landscape composition",
    }

    selected_style = style_text.get(style, "clear, detailed image")
    selected_ratio = ratio_text.get(aspect_ratio, "square composition")
    return f"{prompt}. {selected_style}. {selected_ratio}."


def get_size_from_aspect_ratio(aspect_ratio):
    sizes = {
        "Square 1:1": (1024, 1024),
        "Portrait 9:16": (768, 1360),
        "Landscape 16:9": (1360, 768),
    }
    return sizes.get(aspect_ratio, (1024, 1024))


def create_demo_image(prompt, style, aspect_ratio):
    width, height = get_size_from_aspect_ratio(aspect_ratio)
    demo_width = 768
    demo_height = int(demo_width * height / width)

    image = Image.new("RGB", (demo_width, demo_height), color=(35, 40, 55))
    draw = ImageDraw.Draw(image)

    for y in range(demo_height):
        r = int(35 + y / demo_height * 70)
        g = int(40 + y / demo_height * 50)
        b = int(80 + y / demo_height * 90)
        draw.line([(0, y), (demo_width, y)], fill=(r, g, b))

    title = "PLACEHOLDER DEMO MODE"
    subtitle = f"Style: {style} | Aspect: {aspect_ratio}"
    wrapped_prompt = textwrap.fill(prompt or "Sample text-to-image prompt", width=36)

    draw.rectangle(
        [(32, 32), (demo_width - 32, demo_height - 32)],
        outline=(230, 235, 245),
        width=3,
    )
    draw.text((56, 58), title, fill=(255, 255, 255))
    draw.text((56, 92), subtitle, fill=(220, 230, 255))
    draw.text((56, 136), wrapped_prompt, fill=(255, 255, 255))

    return image


def call_hugging_face_api(token, prompt, negative_prompt, seed, aspect_ratio):
    width, height = get_size_from_aspect_ratio(aspect_ratio)
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "inputs": prompt,
        "parameters": {
            "negative_prompt": negative_prompt,
            "width": width,
            "height": height,
            "seed": seed,
        },
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "The Hugging Face request timed out. The model may still be loading "
            "or the endpoint may be busy."
        ) from error
    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Could not connect to Hugging Face: {error}") from error

    if response.status_code != 200:
        try:
            error_message = response.json()
        except ValueError:
            error_message = response.text
        raise RuntimeError(f"API error {response.status_code}: {error_message}")

    content_type = response.headers.get("content-type", "")
    if "image" not in content_type.lower():
        try:
            message = response.json()
        except ValueError:
            message = response.text
        raise RuntimeError(f"The API did not return an image. Response: {message}")

    try:
        return Image.open(io.BytesIO(response.content))
    except Exception as error:
        raise RuntimeError(f"Could not read the returned image bytes: {error}") from error


st.set_page_config(
    page_title="HW3 Cosmos3-Super-Text2Image App",
    page_icon="image",
    layout="centered",
)

st.markdown(
    """
    <style>
    .main .block-container {
        max-width: 760px;
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }
    img {
        max-width: 100%;
        height: auto;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("HW3 Cosmos3-Super-Text2Image App")

st.markdown(
    """
    **How to use this app**

    1. Enter a text prompt.
    2. Choose the image settings.
    3. Keep **Demo Mode** on for a placeholder result, or turn it off for real generation.
    4. For real generation, enter a Hugging Face Token if the app does not already have one.
    5. Click **Generate Image**.

    Real generation requires a Hugging Face Token and depends on model endpoint availability.
    """
)

st.info(f"Model: `{MODEL_NAME}`")

st.markdown("**Project Links**")
st.markdown(f"- GitHub repo link: [{GITHUB_REPO_URL}]({GITHUB_REPO_URL})")
st.markdown(f"- Streamlit demo link: [{STREAMLIT_DEMO_URL}]({STREAMLIT_DEMO_URL})")

secret_token = get_secret_token()

with st.sidebar:
    st.header("Settings")
    demo_mode = st.checkbox(
        "Demo Mode",
        value=True,
        help="Shows a placeholder result only. Turn this off to call Hugging Face.",
    )

    style = st.selectbox(
        "Image style",
        ["Realistic", "Anime", "Digital Art", "Cinematic", "No extra style"],
    )
    aspect_ratio = st.selectbox(
        "Aspect ratio",
        ["Square 1:1", "Portrait 9:16", "Landscape 16:9"],
    )
    seed = st.number_input("Seed", min_value=0, max_value=999999, value=42, step=1)
    number_of_images = st.slider("Number of images", min_value=1, max_value=4, value=1)

if demo_mode:
    st.warning(
        "Demo Mode is ON. Results are placeholder images for demonstration only. "
        "No real Hugging Face image generation will happen."
    )
else:
    st.success(
        "Demo Mode is OFF. The app will call Hugging Face for real image generation."
    )

if secret_token:
    st.success("HF_TOKEN loaded from Streamlit secrets.")
    hf_token = secret_token
else:
    hf_token = st.text_input(
        "Enter your Hugging Face API Token",
        type="password",
        help="Used only for this app session. Do not hardcode tokens in the project.",
    )

prompt = st.text_area(
    "Text prompt",
    value="A futuristic city on Mars at sunset, highly detailed",
    height=110,
)

negative_prompt = st.text_area(
    "Negative prompt",
    value="blurry, low quality, distorted",
    height=80,
)

generate_button = st.button("Generate Image", type="primary", use_container_width=True)

if generate_button:
    if not prompt.strip():
        st.error("Please enter a text prompt before generating an image.")
    elif demo_mode:
        st.warning(
            "Demo Mode is enabled. This is a placeholder/demo result, not a real "
            "AI-generated image from Hugging Face."
        )
        for image_number in range(number_of_images):
            demo_image = create_demo_image(prompt, style, aspect_ratio)
            st.image(
                demo_image,
                caption=f"Placeholder demo image {image_number + 1}",
                use_container_width=True,
            )
    elif not hf_token:
        st.error(
            "No Hugging Face API token found. Add HF_TOKEN to Streamlit secrets "
            "or enter your token in the password field on this page."
        )
    else:
        full_prompt = make_full_prompt(prompt, style, aspect_ratio)
        with st.spinner("Calling Hugging Face Inference API..."):
            for image_number in range(number_of_images):
                try:
                    generated_image = call_hugging_face_api(
                        token=hf_token,
                        prompt=full_prompt,
                        negative_prompt=negative_prompt,
                        seed=int(seed) + image_number,
                        aspect_ratio=aspect_ratio,
                    )
                    st.image(
                        generated_image,
                        caption=f"Generated image {image_number + 1}",
                        use_container_width=True,
                    )
                except Exception as error:
                    st.error(
                        "Image generation failed. The model may be unavailable, "
                        "loading, too large for the public endpoint, or the response "
                        f"was not an image.\n\nDetails: {error}"
                    )
                    st.stop()
