import json
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

# 1. Definir la función real en Python (Mock)
def obtener_clima(ciudad):
    """Devuelve el clima simulado para una ciudad dada."""
    # En un caso real, aquí haríamos una petición HTTP a una API del clima
    climas = {
        "Madrid": "Soleado y 25 grados",
        "Londres": "Lluvioso y 15 grados",
        "Paris": "Nublado y 18 grados"
    }
    return climas.get(ciudad, "Clima desconocido para esta ciudad")

# 2. Definir el esquema JSON para que el modelo entienda la función y cuándo usarla
tools = [
    {
        "type": "function",
        "function": {
            "name": "obtener_clima",
            "description": "Obtiene el clima actual para una ciudad específica",
            "parameters": {
                "type": "object",
                "properties": {
                    "ciudad": {
                        "type": "string",
                        "description": "El nombre de la ciudad, por ejemplo, 'Madrid' o 'Paris'"
                    }
                },
                "required": ["ciudad"]
            }
        }
    }
]

def main():
    endpoint = "https://ascasomario-ai-103-resource.services.ai.azure.com/openai/v1"
    deployment_name = "gpt-4o"
    token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

    client = OpenAI(
        base_url=endpoint,
        api_key=token_provider
    )

    # 3. Mensajes iniciales (Fíjate en la pregunta del usuario)
    messages = [
        {"role": "system", "content": "Eres un asistente útil y amable."},
        {"role": "user", "content": "¿Qué tiempo hace hoy en Madrid y en Londres?"}
    ]

    print("1. Enviando petición inicial al modelo...\n")
    
    # 4. Primera llamada al modelo, pasándole la definición de nuestras 'tools'
    response = client.chat.completions.create(
        model=deployment_name,
        messages=messages,
        tools=tools,
        tool_choice="auto" # "auto" significa que el modelo decide si usa la función o no
    )
    
    response_message = response.choices[0].message
    
    # Añadimos la respuesta (que es una petición de llamada a función) al historial
    messages.append(response_message)

    # 5. Comprobar si el modelo ha decidido llamar a alguna función
    if response_message.tool_calls:
        print("¡El modelo ha decidido usar una o más herramientas!")
        
        # Iteramos sobre las llamadas (el modelo podría pedir llamar a varias a la vez, ej: Madrid y Londres)
        for tool_call in response_message.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)
            
            print(f"\n  [Ejecutando Localmente] Función solicitada: {function_name}")
            print(f"  [Argumentos extraídos por el modelo]: {function_args}")
            
            # Ejecutar nuestra función Python correspondiente
            if function_name == "obtener_clima":
                function_response = obtener_clima(ciudad=function_args.get("ciudad"))
                
                # 6. Añadir el resultado real de la función al historial para que el modelo lo vea
                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",  # Rol especial "tool" para indicar que es la respuesta de la función
                    "name": function_name,
                    "content": function_response,
                })
                print(f"  [Resultado inyectado]: {function_response}\n")
        
        # 7. Segunda llamada al modelo. Ahora tiene los datos del clima en su contexto ('messages')
        print("2. Enviando los resultados de las funciones de vuelta al modelo...\n")
        second_response = client.chat.completions.create(
            model=deployment_name,
            messages=messages
        )
        print(f"=== Respuesta Final del Modelo ===\n{second_response.choices[0].message.content}")
    else:
        print(f"El modelo decidió responder normalmente sin funciones: {response_message.content}")

if __name__ == "__main__":
    main()
