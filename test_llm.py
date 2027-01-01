from dotenv import load_dotenv
from app.rag.llm import get_llm

load_dotenv()

llm = get_llm()

response = llm.invoke("What is IT support?")

print(response.content)