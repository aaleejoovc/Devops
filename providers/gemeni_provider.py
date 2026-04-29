import os
from google import genai

class GeminiProvider:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    def generate_stream(self, conversation_manager, system_prompt):
        gemini_history = conversation_manager.get_gemini_format()
        
        chat = self.client.chats.create(
            model="gemini-2.0-flash",
            config={"system_instruction": system_prompt},
            history=gemini_history[:-1] 
        )
        
        last_user_msg = gemini_history[-1]["parts"][0]
        response = chat.send_message_stream(last_user_msg)
        
        for chunk in response:
            yield chunk.text