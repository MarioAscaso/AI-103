from promptflow.core import Prompty
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AsyncAzureOpenAI
import asyncio
import sys

# Forzar codificación UTF-8 en Windows para evitar errores con emojis
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

async def main():
    print("1. Cargando archivo .prompty...")
    # Cargamos el archivo que contiene nuestra plantilla y configuración
    prompty = Prompty.load("agente_clima.prompty")
    
    # Preparar credenciales de Azure
    token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")
    
    # Preparar credenciales y configuración
    token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")
    
    client = AsyncAzureOpenAI(
        azure_endpoint="https://ascasomario-ai-103-resource.services.ai.azure.com/",
        azure_deployment="gpt-4o",
        api_version="2024-02-15-preview",
        azure_ad_token_provider=token_provider
    )
    
    ciudad_consultada = "Galicia"
    print(f"\n2. Renderizando prompt para la ciudad: {ciudad_consultada}")
    
    # Renderizamos el prompt (devuelve un string renderizado)
    rendered_prompt = prompty.render(ciudad=ciudad_consultada)
    
    print("\n[Prompt final generado por Prompty]:")
    print("-" * 40)
    print(rendered_prompt)
    print("-" * 40)
        
    print("\n3. Llamando al modelo...")
    
    # Construimos el array de mensajes que espera OpenAI
    chat_messages = [
        {"role": "user", "content": rendered_prompt}
    ]
    
    # Ejecutamos la petición estándar (fijando los parámetros)
    response = await client.chat.completions.create(
        messages=chat_messages,
        model="gpt-4o",
        temperature=0.8,
        max_tokens=300
    )
    
    print(f"\n=== RESPUESTA DEL AGENTE ===")
    print(response.choices[0].message.content)

if __name__ == "__main__":
    asyncio.run(main())
