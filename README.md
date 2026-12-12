<img src="assets/banner.svg" alt="Lab-ChatBot banner" width="100%">

# Lab-ChatBot

A beginner-friendly set of small Python terminal chatbot lessons. The examples progress from simple greetings and question/answer loops to food suggestions, menus, basic input validation, and a final chatbot exercise.

All current lessons use Python's standard library; no API keys, external services, or third-party packages are needed.

> **Learning examples only.** The symptom checker is not a medical tool or diagnosis. It only demonstrates conditional logic.

## Features

- Beginner examples for `print`, `input`, conditionals, loops, and string normalization.
- Small interactive examples for food recommendations and customer menus.
- Basic input validation for ages, shopping amounts, and yes/no symptom answers.
- Automated smoke tests for all lesson scripts.
- An animated, self-contained SVG banner.

## Technology

- Python 3.11 or newer
- Python standard library only

## Project structure

```text
Lab-ChatBot/
├── assets/
│   └── banner.svg
├── 00-chatbot.py             # greeting chatbot
├── 00.1-schatbot.py          # short personal introduction
├── 00.2-chatbot.py           # food suggestions
├── 00.3-chatbot.py           # customer purchase menu
├── 00.4-chatbot.py           # yes/no symptom exercise
├── 01-chatbot.py             # greeting loop
├── 01.1-chatbot.py           # guided conversation
├── 01.2-chatbot.py           # shopping suggestions
├── 01.3-chatbot.py           # final chatbot loop
├── tests/
├── .github/workflows/tests.yml
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation

Clone the repository and optionally create a virtual environment:

```shell
git clone https://github.com/hitgalani/Lab-ChatBot.git
cd Lab-ChatBot
python -m venv .venv
```

Activate the environment if you created one (`source .venv/bin/activate` on macOS/Linux, or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell). No package installation is required; `requirements.txt` documents that the lessons use only the standard library.

## Usage

Run any lesson from the repository root. For example:

```shell
python 00-chatbot.py
python 00.2-chatbot.py
python 00.3-chatbot.py
python 01.3-chatbot.py
```

Follow the prompts in each exercise. Use `bye`, `exit`, or the menu's exit choice where offered to end the loop.

## Results and screenshots

The scripts are interactive terminal exercises. The banner above is the project's visual asset; each lesson prints responses in the terminal. The customer menu starts with three example customers, and the final chatbot responds to a small set of exact greeting phrases.

## Tests

Run all script smoke tests with:

```shell
python -m unittest discover -s tests -v
```

GitHub Actions runs the same tests on pushes and pull requests.

## Author and license

Maintained by [Hit Galani](https://github.com/hitgalani).

The project code is licensed under the MIT License.
