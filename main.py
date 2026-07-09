import os
from google import genai

def ask_gemini():
    print("=== GEMINI AI ASSISTANT ===")
    
    # pull key from env vars so we don't accidentally leak it on github
    api_key = os.environ.get("GEMINI_API_KEY")
    
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not found.")
        print("Please set your API key on your device before running the script.")
        return

    # try connecting to the google client
    try:
        client = genai.Client(api_key=api_key)
    except Exception as e:
        print(f"Failed to initialize client: {e}")
        return

    print("Connection successful! Type 'exit' or 'quit' to stop.\n")

    # standard chat loop
    while True:
        user_prompt = input("You: ").strip()
        
        if not user_prompt:
            continue
            
        if user_prompt.lower() in ['exit', 'quit']:
            print("Closing assistant. Goodbye!")
            break
            
        # simple loading feedback for the console
        print("Gemini: Thinking...", end="\r")
        
        try:
            # using the fast 2.5 flash model for quick responses
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=user_prompt,
            )
            print(f"Gemini: {response.text}\n")
            
        except Exception as e:
            print(f"\nAn error occurred: {e}\n")

if __name__ == "__main__":
    ask_gemini()
  
