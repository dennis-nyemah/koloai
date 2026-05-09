import json
from fastapi import FastAPI

app = FastAPI()

with open("./dataset/phrases.json", "r") as file:
    phrases = json.load(file)

with open("./dataset/conversations.json", "r") as file:
    conversations = json.load(file)

@app.post("/chat")
def chat(data: dict):

    user_message = data["message"].lower()

    # Check conversations FIRST
    for convo in conversations:

        first_message = convo["conversation"][0]["text"].lower()

        if first_message == user_message:

            return {
                "type": "conversation",
                "category": convo["category"],
                "conversation": convo["conversation"]
            }

    # Check phrases SECOND
    for item in phrases:

        if item["phrase"].lower() == user_message:

            return {
                "type": "phrase",
                "matched_phrase": item["phrase"],
                "meaning": item["meaning"],
                "category": item["category"]
            }

    return {
        "response": "I na understand yet."
    }