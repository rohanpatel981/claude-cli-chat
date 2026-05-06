from anthropic import Anthropic

client = Anthropic(api_key = 'your_api_key_here')

def ask(question: str) -> str:
    response = client.messages.create(
        model = 'claude-haiku-4-5-20251001', 
        max_tokens = 1024, 
        messages = [{
            'role' : 'user',
            'content' : question
        }],
    )
    return response.content[0].text

if __name__ == '__main__':
    try:
        question = input('Ask a question: ')
        answer = ask(question)
        print(f"\nAnswer: {answer}\n")
    except Exception as e:
        print(f"Something went wrong: {e}\n")