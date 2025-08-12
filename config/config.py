import os
from dotenv import load_dotenv
load_dotenv()
GROQAPI=os.getenv("GROQAPI")
Model="llama-3.1-8b-instant"