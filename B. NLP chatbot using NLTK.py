import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    [
        r"hi|hello|hey",
        ["Hello!", "Hi there!"]
    ],
    [
        r"what is your name?",
        ["I am an NLP chatbot."]
    ],
    [
        r"how are you?",
        ["I am doing great!"]
    ],
    [
        r"bye",
        ["Goodbye!"]
    ]
]

bot = Chat(pairs, reflections)

bot.converse()