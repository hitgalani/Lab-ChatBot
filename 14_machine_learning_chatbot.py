from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

questions = [
    "hello",
    "hi",
    "how are you",
    "what is your name",
    "bye"
]

answers = [
    "Hello!",
    "Hi!",
    "I am fine!",
    "I am Python Bot!",
    "Goodbye!"
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(questions)

model = MultinomialNB()
model.fit(X, answers)

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    user_vector = vectorizer.transform([user])

    response = model.predict(user_vector)

    print("Bot:", response[0])