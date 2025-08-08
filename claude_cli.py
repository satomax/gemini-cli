import anthropic 
import os 
import sys 
 
api_key = os.getenv('ANTHROPIC_API_KEY') 
if not api_key: 
    print("API key not found") 
    sys.exit(1) 
client = anthropic.Anthropic(api_key=api_key)

if len(sys.argv) > 1:
    question = sys.argv[1]
    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=4000,
            messages=[{"role": "user", "content": question}]
        )
        print(response.content[0].text)
    except Exception as e:
        print(f"Error: {e}")
else:
    print("Please provide a question")