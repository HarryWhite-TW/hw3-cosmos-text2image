# HW3 Workflow Record

## 1. Homework Goal

This homework builds a Streamlit text-to-image web app using Hugging Face and the model `nvidia/Cosmos3-Super-Text2Image`.

The final app can be deployed online with Streamlit Community Cloud and opened on a mobile phone.

## 2. Tools Used

- Gemini Canvas style prompt / AI-assisted app generation
- Codex-assisted code editing and project preparation
- Streamlit for web app UI
- Hugging Face for model/API integration
- GitHub for version control
- Streamlit Community Cloud for online deployment
- iPhone mobile browser for mobile testing

## 3. Development Process

1. Read and analyze the homework requirements.
2. Generate the initial Streamlit app structure using AI assistance.
3. Build the Streamlit UI with:
   - text prompt input
   - image style
   - aspect ratio
   - seed
   - number of images
   - negative prompt
   - Hugging Face API Token password input
4. Add Hugging Face Token handling:
   - first try `st.secrets.get("HF_TOKEN", None)`
   - if no secret exists, use password input on the web page
5. Add Hugging Face API call flow for `nvidia/Cosmos3-Super-Text2Image`.
6. Add error handling for:
   - missing API token
   - request timeout
   - model unavailable
   - non-image response
   - API error response
7. Add Demo Mode as a clearly labeled placeholder fallback because the model is large and endpoint availability may vary.
8. Push the project to GitHub.
9. Deploy the app to Streamlit Community Cloud.
10. Open and test the deployed app on iPhone through a mobile browser.

## 4. API Key Safety

- No real API key or token is hardcoded.
- `.env` and `.streamlit/secrets.toml` are ignored by Git.
- The app supports Streamlit secrets through `HF_TOKEN`.
- The app also supports password input on the web page.

## 5. Demo Mode and Real Generation

- Demo Mode only shows placeholder images.
- Real generation requires turning Demo Mode off and providing a Hugging Face Token.
- Real generation depends on Hugging Face endpoint availability.
- `Cosmos3-Super-Text2Image` is a large model, so API availability may vary.

## 6. Deployment Result

GitHub repo:
https://github.com/HarryWhite-TW/hw3-cosmos-text2image

Streamlit demo:
https://hw3-cosmos-text2image-pwhobrcgb9z79ob6zg7h8s.streamlit.app

## 7. Screenshots

Available screenshots:

![Desktop app home](../screenshots/desktop_app_home.png)
![Mobile home](../screenshots/mobile_home.png)
![Mobile project links](../screenshots/mobile_project_links.png)
![Mobile generate button](../screenshots/mobile_generate_button.png)

Missing screenshot file:

- `screenshots/desktop_demo_result.png`
