from dօtenv import load_dotenv
from openAi import OpenAI

load_dotenv()
client = openAi()

user_prompt = input("Enter your prompt")

responce = client.responce.create(
    modal="gpt-50-nano",
    input="write me a short story  about a group of coders from armenia"
)
print(responce.output_text)