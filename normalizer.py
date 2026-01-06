import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# The new SDK automatically reads GOOGLE_API_KEY from environment variables
client = genai.Client(api_key=os.environ.get("GOOGLE_API_KEY"))

def normalize_code_comments(source_code: str) -> str:
    system_prompt = (
        "You are an expert code comment normalizer. Rewrite comments to be clear, "
        "concise, and professional. Explain the 'why' behind the logic. "
        "Return ONLY the code logic with improved comments."
    )

    try:
        # Use gemini-2.5-flash, the current stable model for 2026
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Source code to process:\n\n{source_code}",
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.1
            )
        )
        
        content = response.text
        
        # Strip potential markdown formatting
        if "```" in content:
            parts = content.split("```")
            if len(parts) >= 3:
                content = parts[1]
                if content.strip().lower().startswith(("python", "cpp", "c")):
                    content = content.split("\n", 1)[-1]
        
        return content.strip()

    except Exception as e:
        return f"Error with Gemini 2.5: {str(e)}"