# Original Homework-Style Prompt

Create a beginner-friendly homework project named `hw3-cosmos-text2image`.

The goal is to build a Streamlit text-to-image web app that can be deployed online and opened on a mobile phone. The app should demonstrate a text-to-image generation workflow using Hugging Face and the model:

```text
nvidia/Cosmos3-Super-Text2Image
```

The app should:

- Use Python and Streamlit.
- Be mobile-friendly.
- Show the title `HW3 Cosmos3-Super-Text2Image App`.
- Explain how to use the app.
- Show the model name.
- Provide inputs for text prompt, image style, aspect ratio, negative prompt, seed, and number of images.
- First try to read a Hugging Face API token from Streamlit secrets using `HF_TOKEN`.
- If no secret is available, ask the user to enter the token in the web page with a password input field.
- Never hardcode an API key or token.
- Include a Generate Image button.
- Try to call the Hugging Face Inference API endpoint for `nvidia/Cosmos3-Super-Text2Image`.
- Display the generated image if the API returns image bytes.
- Show a clear error message if the model is unavailable, the API fails, or the response is not an image.
- Include Demo Mode so the project can still be demonstrated on Streamlit if the Hugging Face model is unavailable.
- Include placeholders for a GitHub repo link and Streamlit demo link.

Also create:

- `requirements.txt` with `streamlit`, `requests`, and `pillow`
- `.gitignore` that excludes secrets, environment files, Python cache folders, and generated image files
- `README.md` with setup, deployment, API key safety, and model availability notes
