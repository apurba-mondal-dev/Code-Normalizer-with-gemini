import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.environ.get("GOOGLE_API_KEY")
if api_key:
    print(f"✅ Success! Google API Key Found: {api_key[:5]}...{api_key[-3:]}")
else:
    print("❌ Error: GOOGLE_API_KEY Not Found.")