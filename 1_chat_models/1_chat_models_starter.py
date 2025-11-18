# from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

llm = ChatMistralAI(model="mistral-small-latest", temperature=0.7)

result = llm.invoke("When will Hexaware Stock price go to 1000 INR?")

print(result.content)

