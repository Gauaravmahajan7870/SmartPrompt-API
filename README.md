# Projects :- 


## Overview :- 

This project is a backend API built using Flask. It takes user input, processes it using a prompt template stored in MongoDB, and generates a response using a language model (Groq API because  its fast , free , easy to use )

The main idea behind this project is to keep the system flexible by storing prompts in the database instead of hardcoding them. It supports both single and multiple inputs.

## Tech Stack used :- 

* Python
* Flask
* MongoDB
* Groq API


## Why This Approach? :- 

* MongoDB is used so that prompt templates can be updated easily without changing the code.
* Flask is simple and lightweight, making it suitable for building APIs quickly.
* Groq API is used because it provides fast responses and is easy to integrate.
* The structure is kept simple so that it can be modified later (for example, switching to OpenAI if needed).


## Features are follows :- 

* Fetches prompt template from database
* Replaces user input dynamically
* Supports single input (`/ask`)
* Supports multiple inputs (`/ask-bulk`)
* Stores response history in database


## Project Structure :- 

project/
│
├── app.py
├── db.py
├── requirements.txt
├── README.md
├── .env.example


## Environment Setup

Create a `.env` file in the root directory and add:

GROQ_API_KEY=your_groq_api_key
MONGO_URI=your_mongodb_connection_string


## Installations

Install dependencies:

pip install -r requirements.txt


## process --> run the Project :- 

python app.py

Server will run at:
http://localhost:5000



## API Endpoints

### POST /ask

Takes a single input and returns response

Request:
{
"userInput": "Your question"
}

Response:
{
"response": "AI generated answer"
}


### POST /ask-bulk

Takes multiple inputs and returns list of responses

Request:
{
"inputs": ["Question 1", "Question 2"]
}

Response:
{
"responses": ["Answer 1", "Answer 2"]
}


## Database :- 

### prompts

Stores prompt template

### history

Stores user input and response



## Points to be noted :- 

* API keys are not included for security reasons
* Add your own keys in `.env` file
* MongoDB can be local or Atlas



## Summary : -

This project shows how to build a simple API using Flask, connect it with MongoDB, and integrate it with an AI model to generate responses.
