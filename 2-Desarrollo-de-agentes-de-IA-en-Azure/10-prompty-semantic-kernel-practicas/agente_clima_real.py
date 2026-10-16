import asyncio
import requests
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.functions import kernel_function
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from semantic_kernel.connectors.ai.open_ai.prompt_execution_settings.azure_chat_prompt_execution_settings import AzureChatPromptExecutionSettings
from semantic_kernel.contents.chat_history import ChatHistory

# Plugin real con llamadas HTTP a Open-Meteo (API Gratuita, sin Keys)
class ClimaRealPlugin:
    @kernel_function(
        name="obtener_clima_real",
        description="Obtiene el clima actual y real de una ciudad. Úsala cada vez que el usuario pregunte por el tiempo o la temperatura."
    )
    def obtener_clima_real(self, ciudad: str) -> str:
        print(f"\n  [Herramienta] Buscando coordenadas para: {ciudad}...")
        
        # 1. Geocoding: Nombre de ciudad -> Latitud/Longitud
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={ciudad}&count=1&language=es&format=json"
        geo_resp = requests.get(geo_url).json()
        
        if "results" not in geo_resp:
            return f"No se pudo encontrar la ciudad {ciudad} en la base de datos."
            
        lat = geo_resp["results"][0]["latitude"]
        lon = geo_resp["results"][0]["longitude"]
        country = geo_resp["results"][0].get("country", "")
        
        print(f"  [Herramienta] Coordenadas encontradas. Consultando clima en vivo para {ciudad}...")
        
        # 2. Obtener Clima actual
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_resp = requests.get(weather_url).json()
        
        current = weather_resp.get("current_weather", {})
        temp = current.get("temperature", "Desconocida")
        wind = current.get("windspeed", "Desconocida")
        
        # Este es el dato en bruto que se devuelve al modelo
        resultado = f"Datos meteorológicos en vivo: En {ciudad} ({country}), la temperatura actual es de {temp}°C con velocidad del viento de {wind} km/h."
        print(f"  [Herramienta] Resultado devuelto al modelo: {temp}°C, {wind} km/h")
        
        return resultado

async def main():
    # Inicializamos el Kernel
    kernel = Kernel()

    # Configuración de Azure OpenAI
    # Para Semantic Kernel (que usa AzureOpenAI por debajo), no añadimos /openai/v1 al final
    endpoint = "https://ascasomario-ai-103-resource.services.ai.azure.com/"
    token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")
    
    chat_service = AzureChatCompletion(
        deployment_name="gpt-4o",
        endpoint=endpoint,
        api_version="2024-02-15-preview", # Es buena práctica fijar la versión de API
        ad_token_provider=token_provider
    )
    kernel.add_service(chat_service)
    
    # Inyectar el plugin en el Kernel
    kernel.add_plugin(ClimaRealPlugin(), plugin_name="ClimaReal")
    
    # Habilitamos el "Tool Call" automático usando la API moderna de Semantic Kernel
    from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior
    settings = AzureChatPromptExecutionSettings(
        function_choice_behavior=FunctionChoiceBehavior.Auto()
    )
    
    # Inicializamos el historial del chat
    history = ChatHistory()
    history.add_system_message("Eres un asistente climático simpático. Tienes acceso a una herramienta de clima en tiempo real. Trata siempre de dar respuestas conversacionales usando los datos de tu herramienta.")
    
    print("\n" + "="*60)
    print("🌤️  Agente Climático en Vivo con Semantic Kernel")
    print("   (Escribe 'salir' para terminar)")
    print("="*60)
    
    while True:
        try:
            user_input = input("\nTú: ")
        except (KeyboardInterrupt, EOFError):
            break
            
        if user_input.lower() in ["salir", "exit", "quit", ""]:
            print("¡Hasta luego!")
            break
            
        history.add_user_message(user_input)
        
        print("Agente: Pensando...", end="", flush=True)
        
        # MAGIA DEL KERNEL: Esta simple llamada gestiona los N viajes de ida y vuelta 
        # para invocar a las herramientas y redactar la respuesta final
        result = await chat_service.get_chat_message_content(
            chat_history=history,
            settings=settings,
            kernel=kernel
        )
        
        print("\r" + " "*20 + "\r", end="") # Limpiar línea "Pensando..."
        print(f"🤖 Agente: {result.content}")
        
        history.add_message(result)

if __name__ == "__main__":
    # Windows fix para asyncio con Semantic Kernel a veces
    import sys
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
    asyncio.run(main())
