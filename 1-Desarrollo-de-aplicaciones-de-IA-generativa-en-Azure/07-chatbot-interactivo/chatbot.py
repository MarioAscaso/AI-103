import os
from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

def main(): 
    # Limpiamos la consola
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Iniciando Asistente de IA...")

    try:
        # 1. Cargar la configuración desde el archivo .env
        load_dotenv()
        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")

        # 2. Configurar la autenticación
        # Utilizamos DefaultAzureCredential para obtener el token desde Entra ID
        # (Esto usa la cuenta con la que has iniciado sesión en Azure CLI / VS Code)
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), "https://ai.azure.com/.default"
        )

        # 3. Inicializar el cliente de OpenAI
        # Lo configuramos para apuntar al endpoint de Azure
        openai_client = OpenAI(
            base_url=azure_openai_endpoint,
            api_key=token_provider
        )
        
        print(f"✅ Conectado exitosamente. Modelo configurado: {model_deployment}")
        print("Escribe 'salir' para terminar la conversación.\n")

        # 4. Bucle principal de conversación
        while True:
            input_text = input('\nTú: ')
            
            if input_text.lower() in ["quit", "salir", "exit"]:
                print("¡Hasta la próxima!")
                break
                
            if len(input_text.strip()) == 0:
                print("Por favor, introduce un prompt válido.")
                continue

            # 5. Enviar el prompt a Azure OpenAI y esperar respuesta
            completion = openai_client.chat.completions.create(
                model=model_deployment,
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un asistente de IA experto y útil. Respondes a las preguntas de forma clara y concisa en español."
                    },
                    {
                        "role": "user",
                        "content": input_text
                    }
                ]
            )
            
            # 6. Mostrar la respuesta en pantalla
            respuesta_ia = completion.choices[0].message.content
            print(f"\nIA: {respuesta_ia}")

    except Exception as ex:
        print(f"\n❌ Ocurrió un error: {ex}")

if __name__ == '__main__': 
    main()
