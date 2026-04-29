from core import ConversationManager
from providers import OpenAIProvider, AnthropicProvider, GeminiProvider

class Chatbot:
    def __init__(self):
        self.conversation = ConversationManager()
        self.providers = [
            ("OpenAI", OpenAIProvider()),
            ("Anthropic", AnthropicProvider()),
            ("Google", GeminiProvider())
        ]
        self.system_prompt = "Eres un asistente útil y conciso."

    def ask(self, user_input):
        self.conversation.add_message("user", user_input)
        
        for name, provider in self.providers:
            try:
                print(f"\n[Sistema: Intentando con {name}...]")
                full_response = ""
                
                for chunk in provider.generate_stream(self.conversation, self.system_prompt):
                    full_response += chunk
                    yield chunk
                
                self.conversation.add_message("assistant", full_response)
                return 

            except Exception as e:
                print(f"\n[Error en {name}]: {e}")
                continue 

        fallback_msg = "Lo siento, todos mis servicios están caídos. Por favor, inténtalo más tarde."
        yield fallback_msg
        self.conversation.add_message("assistant", fallback_msg)