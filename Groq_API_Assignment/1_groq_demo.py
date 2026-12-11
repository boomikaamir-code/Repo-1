from dotenv import load_dotenv
import llm

load_dotenv()

model = llm.get_model("groq/openai/gpt-oss-120b")

response = model.prompt("Explain artificial intelligence in simple words")

print(response.text())