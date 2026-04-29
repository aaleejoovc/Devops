import os
from openai import OpenAI

class OpenAIProvider:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_stream(self, conversation_manager, system_prompt):
        stream = self.client.responses.create(
            model="gpt-4o",
            input=[
                {"role": "system", "content": system_prompt},
                *conversation_manager.get_messages()
            ],
            stream=True
        )
        for event in stream:
            if event.type == "text_delta":
                yield event.text