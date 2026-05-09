from anthropic import Anthropic
import json


class Conversation:
    def __init__(
        self,
        model: str = "claude-haiku-4-5-20251001",
        max_tokens: int = 2048,
        system_prompt: str = "You are a AI senior software engineer. You are helpful, creative, clever, and very friendly.",
    ):
        self.client = Anthropic()
        self.model = model
        self.max_tokens = max_tokens
        self.system_prompt = system_prompt
        self.history = []

    def send(self, message: str) -> str:
        self.history.append({"role": "user", "content": message})
        response = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=self.system_prompt,
            messages=self.history,
        )
        answer = response.content[0].text
        self.history.append({"role": "assistant", "content": answer})
        self.save("conversation.json")
        return answer

    def save(self, path: str) -> None:
        data = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "system_prompt": self.system_prompt,
            "history": self.history,
        }
        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    @classmethod
    def load(cls, path: str) -> "Conversation":
        try:
            with open(path, "r") as f:
                data = json.load(f)
        except FileNotFoundError:
            return cls()
        if not data:
            return cls()
        conversation = cls(
            model=data["model"],
            max_tokens=data["max_tokens"],
            system_prompt=data["system_prompt"],
        )
        conversation.history = data["history"]
        return conversation


if __name__ == "__main__":
    conversation = Conversation.load("conversation.json")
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
