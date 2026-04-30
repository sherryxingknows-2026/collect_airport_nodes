from openai import OpenAI
import json

client = OpenAI(
  base_url="https://nagara.top/v1",
  api_key="sk-4IclJuXSNMeAsgrqfz0UNThFViwH4jV9KVQ49GAqcutm7yLsb75ewFQNxXFcALsq"
)

conversation = [
    {"role": "system", "content": "你是一个友好的聊天助手。"}
]

while True:
    user_input = input("你: ")
    if user_input.lower() in ["退出", "exit"]:
        break

    conversation.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="claude-opus-4-5",
        messages=conversation,
        temperature=0.7,
        max_tokens=500
    )

    reply = response.choices[0].message.content
    print("AI:", reply)

    conversation.append({"role": "assistant", "content": reply})