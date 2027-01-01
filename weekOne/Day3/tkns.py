import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key: 
    raise ValueError("api not found")
client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"

role="user"
prompt1="Hi!"
prompt2="Explain time travelling in detail"
prompt3="Write a 1000 word essay on AI Engineering"
prompts=[prompt1,prompt2,prompt3]
for prompt in prompts:
    msg={
        "role":role,
        "content":prompt
    }
    messages=[msg]
    #Temperature by default is 0 meaning safe, range[0,2]
    response=client.chat.completions.create(model=model, messages=messages)
    usage=response.usage
    print(f"Prompt: {prompt} -->your tokens:{usage.prompt_tokens} completion_tokens: {usage.completion_tokens} total tokens:{usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")

    #print(response)
    #print("----------------------------------------------------------------------------------------------------------------------------------------------------------------")
    #print(response.choices[0].message.content)
