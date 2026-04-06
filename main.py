# 2 endpoints hain —
# /ask      — single sawaal
# /ask-bulk — multiple sawaal ek saath

from flask import Flask, request, jsonify
from db import prompts_collections, history_collections
import os
from  dotenv import load_dotenv
from groq import Groq

load_dotenv()

app = Flask(__name__)

# Groq AI se connection — ye hamara AI brain hai

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ENDPOINT 1 — Single Sawaal


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_input = data["userInput"]

    prompt_doc = prompts_collections.find_one({"_id": "education_Prompt"})
    template = prompt_doc["template"]
    final_prompt = template.replace("{{userInput}}", user_input)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": final_prompt}]
    )
    ai_response = response.choices[0].message.content

    history_collections.insert_one({
        "userInput": user_input,
        "response": ai_response
    })
    return jsonify({"response": ai_response})


# ENDPOINT 2 — Multiple Sawaal

@app.route("/ask-bulk", methods=["POST"])
def ask_bulk():
    data = request.get_json()
    inputs = data["inputs"]
    
    prompt_doc = prompts_collections.find_one({"_id": "education_Prompt"})
    template = prompt_doc["template"]
    
    results = []
    for user_input in inputs:
        final_prompt = template.replace("{{userInput}}", user_input)

        # calling Ai
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": final_prompt}]
        )
        ai_response = response.choices[0].message.content

        # saving history here 
        
        history_collections.insert_one({
            "userInput": user_input,
            "response": ai_response
        })
        results.append(ai_response)

        # return all output here
    
    return jsonify({"responses": results})

# start server 
if __name__ == "__main__":
    app.run(debug=True)