# MongoDB Connection File
# Ye file MongoDB se connect karti hai
# Aur collections ko accessible banati hai

from pymongo import MongoClient
import os
from dotenv import load_dotenv
import certifi  # SSL certificate issue fix karne ke liye

load_dotenv()  # take  keys from .env file 

# MongoDB Atlas se connection banana
# I used certifi because here Python 3.13 are there

mongo_url = os.getenv("MONGO_URI")
db_client = MongoClient(
    mongo_url,
    tls=True,
    tlsCAFile=certifi.where(),
    tlsAllowInvalidCertificates=True
)

# Database select karna
my_db = db_client["intucate_db"]

# Collections — SQL ki tables jaisi
prompts_collections = my_db["prompts"]   # AI prompts is here
history_collections = my_db["history"]  # here we can store history 