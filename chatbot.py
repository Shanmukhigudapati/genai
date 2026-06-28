import os
from llm_client import LLMClient

# Load the AT&T grounding prompt
prompt_path = os.path.join(os.path.dirname(__file__), "prompts", "att_data.md")
with open(prompt_path, "r", encoding="utf-8") as f:
    prompt = f.read()

llm_client = LLMClient()

print("=" * 50)
print("  AT&T Chatbot — powered by Ollama")
print(f"  Model: {llm_client._get_model_name()}")
print("  Type 'exit' to quit.")
print("=" * 50)

while True:
    try:
        user_prompt = input("\nYou: ").strip()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        break

    if user_prompt.lower() in ("exit", "quit", "q"):
        print("Goodbye!")
        break

    if not user_prompt:
        continue

    ans = llm_client.generate_response(prompt, user_prompt)
    print(f"\nBot: {ans}")
