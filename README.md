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
- Demo Mode for showing a clearly labeled placeholder result without calling the API
- Real project links for GitHub and Streamlit deployment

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

Real generation requires turning Demo Mode off and providing a Hugging Face Token.
If Demo Mode is on, the app only shows a placeholder image.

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

https://github.com/HarryWhite-TW/hw3-cosmos-text2image

## 8. Streamlit Demo Link

https://hw3-cosmos-text2image-pwhobrcgb9z79ob6zg7h8s.streamlit.app

## 9. Screenshots

Available screenshots:

![Desktop app home](screenshots/desktop_app_home.png)
![Mobile home](screenshots/mobile_home.png)
![Mobile project links](screenshots/mobile_project_links.png)
![Mobile generate button](screenshots/mobile_generate_button.png)

Missing screenshot file:

- `screenshots/desktop_demo_result.png`

## Workflow Record

See [docs/WORKFLOW_RECORD.md](docs/WORKFLOW_RECORD.md) for the full AI-assisted development, deployment, and mobile testing process.

## 10. Notes about model availability

`nvidia/Cosmos3-Super-Text2Image` is a large model. It may be too large or temporarily unavailable through public Hugging Face Inference API endpoints.

Because of this, the app includes:

- Demo Mode as a placeholder fallback only
- Clear error messages
- Safe handling for missing API keys
- Checks for non-image API responses

These features help the app stay usable for a homework demo even if the model cannot generate an image at the time of testing.

To try real generation:

1. Turn Demo Mode off.
2. Provide a Hugging Face Token through `HF_TOKEN` in Streamlit secrets or the password field in the app.
3. Click Generate Image.

If the model endpoint is unavailable, the app will show an error instead of crashing.
