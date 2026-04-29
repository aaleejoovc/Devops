import os
import anthropic

class AnthropicProvider:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def generate_stream(self, conversation_manager, system_prompt):
        messages = conversation_manager.get_anthropic_format()
        
        with self.client.messages.stream(
            model="claude-3-5-sonnet-latest",
            max_tokens=1024,
            system=system_prompt,
            messages=messages
        ) as stream:
            for text in stream.text_stream:
                yield text