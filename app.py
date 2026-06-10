import os
from dotenv import load_dotenv
from groq import Groq

# 1. Look for groq_config.env or .env automatically
load_dotenv("groqapi.env")
load_dotenv()

# 2. Extract the key securely from your system memory
my_key = os.environ.get("GROQ_API_KEY")

# 3. Check if key was found before starting client
if not my_key:
    print("\n❌ Error: Python still cannot see your GROQ_API_KEY inside your file.")
    print("Please verify your config file text is written exactly as: GROQ_API_KEY=gsk_...")
else:
    # Initialize client safely
    client = Groq(api_key=my_key)
    print("📡 Connecting securely to Groq Cloud...")
    
    # Call the active model
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": "Give me a motivation quote for someone starting from 0 to hero."}]
    )
    print("\n🤖 Groq Llama3.1 says:\n")
    print(completion.choices[0].message.content)