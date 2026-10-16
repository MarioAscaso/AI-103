import asyncio
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.functions import kernel_function
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

# 1. Definimos un "Plugin" (Herramienta). 
# Nota la diferencia: no tenemos que escribir un esquema JSON manual.
# El framework lee los decoradores (@kernel_function) y los tipos de datos de Python.
class ClimaPlugin:
    @kernel_function(
        name="obtener_clima",
        description="Obtiene el clima actual para una ciudad específica"
    )
    def obtener_clima(self, ciudad: str) -> str:
        climas = {
            "Madrid": "Soleado y 25 grados",
            "Londres": "Lluvioso y 15 grados",
            "Paris": "Nublado y 18 grados"
        }
        return climas.get(ciudad, "Clima desconocido")

async def main():
    # 2. Inicializar el núcleo (Kernel), que es el "cerebro" del agente
    kernel = Kernel()

    # 3. Configurar el modelo de Azure OpenAI
    endpoint = "https://ascasomario-ai-103-resource.services.ai.azure.com/openai/v1"
    token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")
    
    chat_completion = AzureChatCompletion(
        deployment_name="gpt-4o",
        endpoint=endpoint,
        ad_token_provider=token_provider
    )
    kernel.add_service(chat_completion)
    
    # 4. Inyectar nuestro plugin en el Kernel
    kernel.add_plugin(ClimaPlugin(), plugin_name="Clima")
    
    # 5. Ejecutar la llamada. 
    # Fíjate que AQUÍ DESAPARECE EL BUCLE. El Kernel se encarga de:
    # - Enviar el prompt
    # - Ver si el modelo pide una herramienta
    # - Ejecutar la herramienta en Python automáticamente
    # - Devolver el resultado al modelo
    
    print("Enviando petición a través de Semantic Kernel...")
    pregunta = "¿Qué tiempo hace hoy en Madrid y en Londres?"
    
    # Enable auto-invocation (el kernel llamará a la función por nosotros)
    from semantic_kernel.connectors.ai.open_ai.prompt_execution_settings.azure_chat_prompt_execution_settings import AzureChatPromptExecutionSettings
    settings = AzureChatPromptExecutionSettings(tool_choice="auto")
    
    # Ejecutamos
    resultado = await kernel.invoke_prompt(
        prompt=pregunta,
        settings=settings
    )
    
    print(f"\nRespuesta Final del Agente:\n{resultado}")

if __name__ == "__main__":
    # asyncio.run(main())
    print("Archivo de demostración de Semantic Kernel creado con éxito.")
