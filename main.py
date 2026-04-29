import os
from dotenv import load_dotenv
from core import Chatbot

load_dotenv()

def main():
    bot = Chatbot()
    print("="*30)
    print("Chatbot con Fallback Activo")
    print("Escribe '/salir' para finalizar")
    print("="*30)

    while True:
        try:
            user_input = input("\nUsuario: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == "/salir":
                print("¡Hasta luego!")
                break

            print("Asistente: ", end="", flush=True)

            for chunk in bot.process_message(user_input):
                print(chunk, end="", flush=True)
            print()

        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()