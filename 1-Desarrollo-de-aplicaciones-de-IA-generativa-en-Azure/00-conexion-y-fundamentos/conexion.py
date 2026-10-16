from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# El endpoint completo del proyecto de Foundry (copiado de tu entorno)
PROJECT_ENDPOINT = "https://ascasomario-ai-103-resource.services.ai.azure.com/api/projects/ascasomario-AI-103"

try:
    # Inicialización oficial con el SDK moderno de Microsoft Foundry
    with AIProjectClient(
        endpoint=PROJECT_ENDPOINT,
        credential=DefaultAzureCredential()
    ) as project_client:
        
        print("¡Conexión exitosa! El entorno seguro está listo y autenticado con Entra ID.")

except Exception as e:
    print(f"Error de conexión: {e}")
    