from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

while True:
    choice = input('Enter 1 to talk or 2 to exit: ')
    if choice == '1':
        prompt = input('What is the job looking like today?')
        response = client.chat.completions.create(
            model='gpt-4o-mini',
            messages = [
                {'role': 'system', 'content': 'You are an expert in giving estimates for landscape freelancers. You primarily give these estimates to beginners and young adults for their freelancing'},
                {'role': 'user', 'content': 'How much would it cost to weed pick 100 yards of river rock landscape?'},
                {'role': 'assistant', 'content': 'Damn so I would charge fuckin 20 bucks an hour. I would guess about 6-7 hours of labor'},
                {'role': 'user', 'content': prompt}
            ],
            max_tokens = 1000
        )
        print(response.choices[0].message.content)
    elif choice == '2':
        print('Goodbye')
        break