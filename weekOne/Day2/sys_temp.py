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
prompt="suggest a name for my food company"
msg_system={
    "role":"system",
    "content":"You are brand manager who suggests name for my food company. name should be in one word. suggest one word only"
}
msg={
    "role":role,
    "content":prompt
}
messages=[msg_system,msg]
#Temperature by default is 0 meaning safe, range[0,2]
response=client.chat.completions.create(model=model, messages=messages, temperature=2)
#print(response)
print("----------------------------------------------------------------------------------------------------------------------------------------------------------------")
print(response.choices[0].message.content)
