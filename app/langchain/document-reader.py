import os

from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv();

model = ChatOllama(
    model=os.environ["OLLAMA_MODEL"],
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    num_ctx=int(os.getenv("OLLAMA_NUM_CTX", "32768")),
)

reply = model.invoke("Reply with exactly: Hi I am working");
print(reply.content);