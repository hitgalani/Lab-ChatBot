from langchain_openai import ChatOpenAI

from langchain_core.messages import HumanMessage

import os

os.environ["OPENAI_API_KEY"] = "YOUR_API_KEY"

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

while True:

    user = input("You: ")

    if user.lower() == "exit":
        break

    response = llm.invoke([
        HumanMessage(content=user)
    ])

    print("Bot:", response.content)