from core.conversation import ConversationManager
from providers.openai_provider import OpenAIProvider
from providers.anthropic_provider import AnthropicProvider
from providers.gemini_provider import GeminiProvider

class Chatbot:
    def __init__(self):
        self.manager = ConversationManager()
        self.system_prompt = "Eres un asistente experto."
        self.providers = [
            ("OpenAI", OpenAIProvider()),
            ("Anthropic", AnthropicProvider()),
            ("Google", GeminiProvider())
        ]

    def process_message(self, user_text):
        self.manager.add_message("user", user_text)
        
        for name, provider in self.providers:
            try:
                yield f"\n[Sistema: Intentando conectar con {name}...]\n"
                
                full_response = ""
                for chunk in provider.generate_stream(self.manager, self.system_prompt):
                    full_response += chunk
                    yield chunk
                
                self.manager.add_message("assistant", full_response)
                return 

            except Exception as e:
                yield f"\n[Sistema: {name} no disponible. Cambiando de proveedor...]\n"
                continue

        error_msg = "Error crítico: Ningún proveedor de IA está respondiendo."
        yield error_msg
        self.manager.add_message("assistant", error_msg)