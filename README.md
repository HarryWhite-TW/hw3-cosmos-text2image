# HW3 Cosmos3-Super-Text2Image App

## 1. Project Goal

This project is a beginner-friendly Streamlit web app for a homework assignment. It demonstrates a simple text-to-image generation workflow using Hugging Face.

The app is designed to run locally, deploy to Streamlit Community Cloud, and open on a mobile phone.

## 2. Model

The app uses this Hugging Face model:

```text
nvidia/Cosmos3-Super-Text2Image
```

## 3. Features

- Mobile-friendly Streamlit page
- Text prompt input
- Image style selector
- Aspect ratio selector
- Negative prompt input
- Seed input
- Number of images selector
- Hugging Face API token input
- Streamlit secrets support using `HF_TOKEN`
- Generate Image button
- Error handling if the model or API is unavailable
- Demo Mode for showing a placeholder result without calling the API
- Placeholder links for GitHub and Streamlit deployment

## 4. How to Run Locally

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal.

## 5. API Key Safety

Do not hardcode Hugging Face API keys in the code.

You can enter your Hugging Face token on the web page when the app is running.

You can also set the token in Streamlit secrets:

```toml
HF_TOKEN = "your_hugging_face_token_here"
```

For local testing, this file is usually:

```text
.streamlit/secrets.toml
```

The `.gitignore` file excludes `.streamlit/secrets.toml` so the token is not uploaded to GitHub.

## 6. Streamlit Deployment

To deploy on Streamlit Community Cloud:

1. Push this project to a GitHub repository.
2. Go to Streamlit Community Cloud.
3. Create a new app from the GitHub repository.
4. Set the main file path to:

```text
app.py
```

5. If you want to use the real Hugging Face API, add this secret in the Streamlit app settings:

```toml
HF_TOKEN = "your_hugging_face_token_here"
```

6. Deploy the app and open the Streamlit URL on a phone.

If you do not add a secret, the app can still open. Users can enter the Hugging Face token on the web page, or use Demo Mode.

## 7. GitHub Repo Link

TODO: Add your GitHub repository link here.

## 8. Streamlit Demo Link

TODO: Add your Streamlit demo link here.

## 9. Screenshots

TODO: Add screenshots of the app here.

## 10. Notes about model availability

The model may be too large or temporarily unavailable through public Hugging Face Inference API endpoints.

Because of this, the app includes:

- Demo Mode
- Clear error messages
- Safe handling for missing API keys
- Checks for non-image API responses

These features help the app stay usable for a homework demo even if the model cannot generate an image at the time of testing.
