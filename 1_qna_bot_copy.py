from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model = "gemini-3.8-flash")

while True:
    query = input("User: ")

    if query.lower() in ["quit", "bye", "exit"]:
        print("GoodBye Tata")
        break

    res = llm.invoke(query)
    print("AI: ", res.content, "\n")