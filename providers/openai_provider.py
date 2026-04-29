import os
from openai import OpenAI

class OpenAIProvider:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_stream(self, messages, system_prompt):
        formatted_msgs = [{"role": "system", "content": system_prompt}] + messages
        stream = self.client.chat.completions.create(
            model="gpt-4o",
            messages=formatted_msgs,
            stream=True
        )
        for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content