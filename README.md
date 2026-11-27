# Password Strength Analyzer

A beginner-friendly password strength checker built with Python and Streamlit.

## Features
- Checks password length and character variety
- Flags a few common/simple password patterns
- Gives a strength category and improvement suggestions
- Shows a rough character-set entropy estimate
- Does not save passwords

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

## Deploy as a URL
Push this folder to a GitHub repository, then create a new app at
https://share.streamlit.io/ and select `app.py` as the main file.

## Note
This is an educational project, not a professional password-auditing service.
The entropy figure is a rough estimate and should not be interpreted as crack time.
