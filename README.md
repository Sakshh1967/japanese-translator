# 🇯🇵 Japanese Translator

A simple web app that translates text into Japanese, built with **Python**, **Streamlit** and the **requests** library.

## 🖼️ Screenshot

![App Screenshot](static/images.png)

## ✨ Features

- Translate text to Japanese instantly
- Clean and simple Streamlit interface
- Translation logic separated from the UI code
- API key kept safe in a `.env` file
- Fast dependency management with `uv`

## 🛠️ Tech Stack

- Python 3.8+
- [Streamlit](https://streamlit.io/) for the UI
- [requests](https://requests.readthedocs.io/) for calling the translation API
- [uv](https://docs.astral.sh/uv/) for package and environment management

## 📁 Project Structure

```
japanese-translator/
├── static/            # Images and static assets (screenshots)
├── .env               # Environment variables (API keys) - not committed
├── .gitignore
├── .python-version    # Python version used by uv
├── main.py            # Entry point
├── translate.py       # Translation logic (API calls using requests)
├── ui.py              # Streamlit user interface
├── pyproject.toml     # Project metadata and dependencies
├── uv.lock            # Locked dependency versions
└── README.md
```

## 🚀 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/japanese-translator.git
   cd japanese-translator
   ```

2. **Install dependencies with uv**

   ```bash
   uv sync
   ```

   Without uv:

   ```bash
   pip install streamlit requests python-dotenv
   ```

3. **Create a `.env` file** in the project root

   ```env
   API_KEY=your_api_key_here
   ```

## ▶️ Usage

```bash
uv run streamlit run ui.py
```

Then open `http://localhost:8501` in your browser.

1. Type or paste the text you want to translate.
2. Click the **Translate** button.
3. The Japanese translation appears below.

## ⚙️ How It Works

1. The user enters text in the Streamlit UI (`ui.py`).
2. `translate.py` sends the text to the translation API using `requests`.
3. The API returns the translated text as JSON.
4. Streamlit displays the result on the page.

## 🔮 Future Improvements

- Support more languages
- Add Hiragana / Katakana / Romaji output
- Translation history
- Text-to-speech for pronunciation
- Deploy on Streamlit Community Cloud

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Saksham**
B.Tech (AI & Data Science)