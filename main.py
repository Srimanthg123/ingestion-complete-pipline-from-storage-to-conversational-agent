import os
from openai import AzureOpenAI
from dotenv import load_dotenv
import json

# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------
load_dotenv()

AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
LLM_DEPLOYMENT_NAME = os.getenv("LLM_DEPLOYMENT_NAME")

AZURE_SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
AZURE_SEARCH_KEY = os.getenv("AZURE_SEARCH_KEY")
AZURE_SEARCH_INDEX_NAME = os.getenv("AZURE_SEARCH_INDEX_NAME")

# Basic validation (helps catch config issues early)
required_vars = [
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_KEY,
    LLM_DEPLOYMENT_NAME,
    AZURE_SEARCH_ENDPOINT,
    AZURE_SEARCH_KEY,
    AZURE_SEARCH_INDEX_NAME,
]

if not all(required_vars):
    raise ValueError("❌ One or more environment variables are missing. Check your .env file.")

# --------------------------------------------------
# 2. Initialize Azure OpenAI Client
# --------------------------------------------------
client = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_KEY,
    api_version="2024-02-01"
)

# --------------------------------------------------
# 3. Ask a question (HR Policy related)
# --------------------------------------------------
user_question = "What is the work from home policy at BrightWave Technologies?"

print("\nAsking question:")
print(user_question)
print("-" * 60)

response = client.chat.completions.create(
    model=LLM_DEPLOYMENT_NAME,
    messages=[
        {
            "role": "system",
            "content": (
                "You are an HR Policy Assistant. "
                "Answer ONLY using the provided HR policy documents. "
                "If the answer is not present in the document, clearly say so."
            ),
        },
        {
            "role": "user",
            "content": user_question,
        }
    ],
    extra_body={
        "data_sources": [
            {
                "type": "azure_search",
                "parameters": {
                    "endpoint": AZURE_SEARCH_ENDPOINT,
                    "index_name": AZURE_SEARCH_INDEX_NAME,
                    "authentication": {
                        "type": "api_key",
                        "key": AZURE_SEARCH_KEY
                    }
                }
            }
        ]
    }
)

# --------------------------------------------------
# 4. Print the Answer
# --------------------------------------------------
answer = response.choices[0].message.content

print("\n--- Answer ---")
print(answer)
print("\n" + "=" * 60 + "\n")

# --------------------------------------------------
# 5. Print Citations (Proof of RAG)
# --------------------------------------------------
message = response.choices[0].message

print("--- Citations & Source Context ---")

if hasattr(message, "context") and message.context:
    tool_messages = message.context.get("messages", [])
    if not tool_messages:
        print("No citation messages found.")
    else:
        for msg in tool_messages:
            if msg.get("role") == "tool":
                try:
                    content = json.loads(msg.get("content", "{}"))
                    print(json.dumps(content, indent=2))
                except json.JSONDecodeError:
                    print(msg.get("content"))
else:
    print("No citations returned (answer may be outside document scope).")

