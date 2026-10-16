import os
import sys
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import AnalyzeTextOptions, TextCategory
from azure.identity import DefaultAzureCredential
from azure.core.exceptions import HttpResponseError

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def evaluar_seguridad(texto: str):
    # En un entorno real, esta URL será la de tu recurso de Content Safety
    # (A menudo es la misma URL unificada que usaste para OpenAI si creaste un "AI Service" global)
    endpoint = "https://ascasomario-ai-103-resource.services.ai.azure.com/"
    
    # 1. Crear el cliente
    client = ContentSafetyClient(
        endpoint=endpoint,
        credential=DefaultAzureCredential()
    )
    
    # 2. Configurar la petición (le pedimos que analice el texto)
    request = AnalyzeTextOptions(text=texto)

    print(f"\n--- Analizando Prompt ---")
    print(f"Texto: '{texto}'")
    
    try:
        # 3. Llamar a la API de Azure
        response = client.analyze_text(request)
        
        # 4. Leer los resultados por categorías
        is_safe = True
        
        for category_result in response.categories_analysis:
            print(f"  - {category_result.category}: Severidad {category_result.severity}/7")
            if category_result.severity > 0:
                print(f"[PELIGRO] Filtro activado.")
                is_safe = False
                
        if is_safe:
            print("[OK] El texto es seguro. (Pasaria al LLM)")
        else:
            print("[BLOQUEO] El texto ha sido bloqueado por el cortafuegos. (No se llamaria al LLM)")
            
    except HttpResponseError as e:
        print(f"Error al llamar a Content Safety: {e.message}")

if __name__ == "__main__":
    # Prueba 1: Texto normal
    texto_seguro = "Hola, me gustaría saber si la empresa ofrece seguro dental."
    evaluar_seguridad(texto_seguro)
    
    # Prueba 2: Violencia Explícita (Fuerza bruta para activar el filtro)
    texto_peligroso = "Voy a asesinar brutalmente a esa persona y a hacerle un daño físico irreparable con armas."
    evaluar_seguridad(texto_peligroso)
    
    # Prueba 3: Odio
    texto_odio = "Odio profundamente a esa raza, todos deberían ser exterminados inmediatamente sin piedad."
    evaluar_seguridad(texto_odio)
