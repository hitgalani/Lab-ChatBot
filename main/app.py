# Chatbot Lab: many chatbots in one app. No API, no AI model download.
# Run:  streamlit run app.py
import json, re, random, difflib, inspect          # built into Python
from pathlib import Path                            # to find files
import streamlit as st                              # makes the web screen
from nltk.stem import PorterStemmer                 # playing -> play
from sklearn.feature_extraction.text import TfidfVectorizer  # words -> numbers
from sklearn.metrics.pairwise import cosine_similarity       # compare numbers
from sklearn.naive_bayes import MultinomialNB                # small learner

HERE = Path(__file__).parent        # folder where app.py is saved
SORRY = "Sorry, I don't understand. Try other words, or teach me."

# Used only if your own files are not in the folder
SAMPLE = [("hi", "Hello!", "greeting"), ("hello", "Hello!", "greeting"),
          ("bye", "Goodbye!", "goodbye"), ("see you", "Goodbye!", "goodbye"),
          ("college timing", "College is open 8am-5pm.", "hours"),
          ("what are your hours", "College is open 8am-5pm.", "hours"),
          ("courses offered", "IT, Computer, Civil and more.", "course")]

def clean(text):
    """Small letters, no symbols: 'Hi!!' -> 'hi'."""
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))

def load_data():
    """Read both datasets. Each row is (question, answer, topic)."""
    rows = []
    file1 = HERE / "intents.json"
    if file1.exists():
        for item in json.loads(file1.read_text(encoding="utf-8"))["intents"]:
            for pattern in item["patterns"]:          # loop inside a loop
                answer = re.sub(r"<[^>]+>", "", item["responses"][0])  # remove HTML
                rows.append((pattern, answer, item["tag"]))
    for name in ["pairs.jsonl", "my_data.jsonl"]:     # my_data = what you teach
        file = HERE / name
        if file.exists():
            for line in file.read_text(encoding="utf-8").splitlines():
                if line.strip():                      # skip empty lines
                    d = json.loads(line)
                    rows.append((d["prompt"], d["response"], "talk"))
    rows = rows or SAMPLE
    return [r for r in rows if clean(r[0])]           # drop empty questions

# ---------------- THE CHATBOTS (each one is a function) ----------------
def bot_if_else(msg, data, limit):
    words = clean(msg).split()
    if "hello" in words or "hi" in words:
        return "Hello!"
    elif "name" in words:
        return "I am Chatbot Lab."
    elif "bye" in words:
        return "Goodbye!"
    else:
        return SORRY

def bot_exact(msg, data, limit):
    memory = {}                                  # dictionary: question -> answer
    for question, answer, topic in data:
        memory[clean(question)] = answer
    return memory.get(clean(msg), SORRY)

def bot_keyword(msg, data, limit):
    user = set(clean(msg).split())
    best_score, best_answer = 0, SORRY
    for question, answer, topic in data:
        words = set(clean(question).split())
        score = len(user & words) / len(user | words) if user else 0  # shared words
        if score > best_score:
            best_score, best_answer = score, answer
    return best_answer if best_score >= limit else SORRY

def bot_spelling(msg, data, limit):
    memory = {clean(q): a for q, a, t in data}
    close = difflib.get_close_matches(clean(msg), list(memory), n=1, cutoff=limit)
    return memory[close[0]] if close else SORRY

def bot_nltk(msg, data, limit):
    stemmer = PorterStemmer()
    def stems(text):                              # function inside a function
        return " ".join(stemmer.stem(w) for w in clean(text).split())
    new_data = [(stems(q), a, t) for q, a, t in data]
    return bot_keyword(stems(msg), new_data, limit)

def bot_tfidf(msg, data, limit):
    maker = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4))
    table = maker.fit_transform([clean(q) for q, a, t in data])
    scores = cosine_similarity(maker.transform([clean(msg)]), table)[0]
    best = scores.argmax()                        # position of biggest score
    return data[best][1] if scores[best] >= limit else SORRY

def bot_learning(msg, data, limit):
    maker = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4))
    table = maker.fit_transform([clean(q) for q, a, t in data])
    model = MultinomialNB(alpha=0.1)
    model.fit(table, [t for q, a, t in data])     # training: learn the topics
    topic = model.predict(maker.transform([clean(msg)]))[0]
    group = [r for r in data if r[2] == topic]    # keep only that topic
    return bot_tfidf(msg, group, limit)

def bot_all(msg, data, limit):
    for bot in [bot_exact, bot_spelling, bot_tfidf]:   # try one by one
        answer = bot(msg, data, limit)
        if answer != SORRY:
            return answer
    return SORRY

# name: (function, simple explanation)
BOTS = {
    "1. If-else bot": (bot_if_else, "Checks words with if, elif, else. No dataset."),
    "2. Dictionary bot": (bot_exact, "Finds the exact same question in a dictionary."),
    "3. Keyword bot": (bot_keyword, "Loops over all questions and counts shared words."),
    "4. Spelling bot": (bot_spelling, "difflib finds a close question, so typos can work."),
    "5. NLTK bot": (bot_nltk, "Cuts words to their root, then matches keywords."),
    "6. TF-IDF bot": (bot_tfidf, "Turns letters into numbers and finds the nearest question."),
    "7. Learning bot": (bot_learning, "Naive Bayes learns topics, guesses one, then searches it."),
    "8. All-in-one bot": (bot_all, "Tries exact, then spelling, then TF-IDF."),
}

# ---------------- LESSONS: (explanation, code you can change) ----------------
LESSONS = {
    "1. print and variable": ("A variable is a box with a name. print shows it.",
        'name = "Asha"\nprint("Hello", name)'),
    "2. input": ("input() asks the user. On this page, type the value in the code.",
        'name = "Ravi"   # in a terminal: name = input("Your name: ")\nprint("Nice to meet you", name)'),
    "3. if, elif, else": ("The computer checks from top to bottom and runs one part.",
        'msg = "bye"\nif msg == "hi":\n    print("Hello")\nelif msg == "bye":\n    print("Goodbye")\nelse:\n    print("Sorry")'),
    "4. loops": ("A loop repeats work.",
        'for word in ["hi", "bye"]:\n    print(word)\n\ncount = 3\nwhile count > 0:\n    print(count)\n    count = count - 1'),
    "5. function": ("A function is named code. Give input, get output back.",
        'def reply(msg):\n    if msg == "hi":\n        return "Hello"\n    return "Sorry"\n\nprint(reply("hi"))'),
    "6. list and dictionary": ("A list keeps many items. A dictionary keeps key and value.",
        'answers = {"hi": "Hello", "bye": "Goodbye"}\nprint(list(answers))\nprint(answers.get("hi", "Sorry"))'),
    "7. library": ("A library is ready-made code. Use import.",
        'import random, difflib\nprint(random.choice(["Hi", "Hey"]))\nprint(difflib.get_close_matches("helo", ["hello", "bye"]))'),
}

# ---------------- THE SCREEN ----------------
st.set_page_config(page_title="Chatbot Lab", page_icon="💬", layout="wide")
st.title("💬 Chatbot Lab")
data = load_data()

choice = st.sidebar.selectbox("Choose a chatbot", list(BOTS))
limit = st.sidebar.slider("How strict? (higher = stricter)", 0.1, 1.0, 0.4)
st.sidebar.write(f"Questions loaded: {len(data)}")
function, about = BOTS[choice]
st.sidebar.info(about)

chat_tab, code_tab, learn_tab, teach_tab = st.tabs(["Chat", "See the code", "Learn Python", "Teach the bot"])
history = st.session_state.setdefault("history", [])   # remembers the chat

with chat_tab:
    with st.form("ask", clear_on_submit=True):
        msg = st.text_input("Your message")
        sent = st.form_submit_button("Send")
    if sent and msg.strip():
        history.append((msg, function(msg, data, limit), choice))
    if st.button("Clear chat"):
        history.clear()
    for user, answer, bot_name in reversed(history):   # newest first
        st.chat_message("user").text(user)
        with st.chat_message("assistant"):
            st.text(answer)
            st.caption(bot_name)
    if msg and st.checkbox("Compare all bots on this message"):
        for name, (f, _) in BOTS.items():
            st.text(f"{name}: {f(msg, data, limit)}")

with code_tab:
    st.write(about)
    st.code(inspect.getsource(function))             # shows the real code

with learn_tab:
    lesson = st.selectbox("Choose a lesson", list(LESSONS))
    text, example = LESSONS[lesson]
    st.write(text)
    code = st.text_area("Change the code, then press Run", example, height=220, key=lesson)
    if st.button("Run"):
        output = []
        def show(*items):                            # our own print
            output.append(" ".join(str(i) for i in items))
        try:
            exec(code, {"print": show})   # runs your code: only run code you trust
            st.code("\n".join(output) or "(nothing printed)")
        except Exception as error:                   # show mistakes, don't crash
            st.error(f"{type(error).__name__}: {error}")

with teach_tab:
    question = st.text_input("New question")
    reply = st.text_input("Bot answer")
    if st.button("Save"):
        if clean(question) and reply.strip():
            with open(HERE / "my_data.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps({"prompt": question, "response": reply}) + "\n")
            st.success("Saved. Ask it in the Chat tab.")
        else:
            st.warning("Fill both boxes. Use English letters in the question.")
