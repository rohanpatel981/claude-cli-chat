from anthropic import Anthropic

class Conversation:
    def __init__(self, model: str = "claude-haiku-4-5-20251001", max_tokens: int = 2048):
        self.client = Anthropic()
        self.model = model
        self.max_tokens = max_tokens
        self.history = []

    def send(self, message: str) -> str:
        self.history.append({"role": "user", "content": message})
        response = self.client.messages.create(
            model = self.model,
            max_tokens = self.max_tokens,
            messages = self.history)
        answer  = response.content[0].text
        self.history.append({"role": "assistant", "content": answer})
        return answer
    
if __name__ == "__main__":
    conversation = Conversation()
    print("Welcome to the Claude chat! Type 'exit' to quit.")
    try:
        while True:
            user_input = input("You: ")
            if user_input.lower() == "exit":
                print("Goodbye!")
                break
            response = conversation.send(user_input)
            print(f"Claude: {response}")
    except KeyboardInterrupt:
        print("\nGoodbye!")
