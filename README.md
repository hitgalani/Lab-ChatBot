# Lab-ChatBot

Lab-ChatBot is a collection of beginner and intermediate Python chatbot and applied-AI lessons. The numbered files progress from basic `print`/`input` examples to rule-based, NLP, machine-learning, deep-learning, local-model, and OpenAI examples.

## Project structure

- `01_rule_based.py` through `11_echo_chatbot.py`: introductory chatbot lessons.
- `12_rule_based_chatbot.py` through `19_streamlit_openai_app.py`: advanced chatbot examples.
- `20_customer_purchase_prediction.py` through `26_sentiment_classification.py`: applied-AI exercises.
- `Notes.md`: reference notes.
- `assets/`: project banner files.
- `fun/`: additional experimental chatbot files and datasets. This folder is excluded by `.gitignore`.

The `fun/Bad-ChatBot/` and `fun/Good-ChatBot/` entries reference `mastibot_chatbot.py`, but that module is not present in the repository. Do not expect those files to run until the missing module is provided. No replacement `mastibot_chatbot.py` is included.

## Installation

Python 3.11 is recommended.

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Some examples require optional external tools or credentials:

- OpenAI examples require `OPENAI_API_KEY` in your environment.
- The Ollama example requires Ollama and the `llama3.2` model.
- The Hugging Face example may download model data.
- NLTK examples may require additional NLTK data.

## Run an example

From the repository root:

```bash
python 01_rule_based.py
```

Example interaction:

```text
You: hi
Bot: Hi there!
You: bye
Bot: Goodbye!
```

Run advanced examples with their file name, for example:

```bash
python 13_nltk_chatbot.py
streamlit run 19_streamlit_openai_app.py
```
