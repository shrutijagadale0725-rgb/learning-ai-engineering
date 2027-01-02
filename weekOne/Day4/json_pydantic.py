
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import json

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("api not found")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"
role="user"

#structure it
from pydantic import BaseModel

class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}

system_prompt=f"""
Extract the personal information from the ticket strictly based on this schema.
Return all three fields: name, email and issue.
If any information is missing, use an empty string.

Give a valid JSON output.

{schema}
"""

message_system={
    "role":"system",
    "content":system_prompt
}

text="Hello My name is Shruti. I have an Iphone which is not workinng at all. my address is solapur. my email is abc@gmail.com. my contact is 1234567"

prompt=f"""
This is a customer ticket. Please extract the personal information from this.
{text}
"""

msg={
    "role":role,
    "content":prompt
}

messages=[message_system,msg]
response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)
answer=response.choices[0].message.content
print(answer)

#convert json into python dictionary
raw_json=answer
data_file=json.loads(raw_json)

#validate using pydantic
ticket=Ticket(**data_file)

#print extracted information
print(ticket.name)
print(ticket.email)
print(ticket.issue)