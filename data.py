from db import prompts_collections

edu_prompt = {
    "_id": "education_Prompt",
    "template": "You are an expert in education domain. Answer the following: {{userInput}}"
}

# education - domain ka AI prompt
# {{userInput}} —its like placeholder 
# Jahan user ka sawaal jayega

prompts_collections.insert_one(edu_prompt)
print("prompt inserted successfuly!")

