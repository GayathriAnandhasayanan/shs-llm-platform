import requests

question = "In one sentence, what is a survey in social science?"

response = requests.post(
    "http://localhost:8080/v1/chat/completions",
    json={"messages": [{"role": "user", "content": question}]},
    timeout=120,
)
answer = response.json()["choices"][0]["message"]["content"]
print("Question:", question)
print("Answer:", answer)