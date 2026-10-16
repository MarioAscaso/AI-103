from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

endpoint = "https://ascasomario-ai-103-resource.services.ai.azure.com/openai/v1"
deployment_name = "gpt-4o"
token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

client = OpenAI(
    base_url=endpoint,
    api_key=token_provider
)

# 1. Simulamos el contexto que habríamos recuperado de una base de datos (Azure AI Search)
documento_recuperado = """
Las políticas de vacaciones de la empresa Contoso indican que cada empleado 
tiene derecho a 22 días laborables de vacaciones al año. Además, se otorga 
un día extra por cada 5 años de antigüedad en la empresa.
"""

# 2. Construimos el System Prompt diseñado para RAG (Estricto)
# Nota cómo le decimos explícitamente qué hacer si no sabe la respuesta
system_prompt = f"""Eres un asistente de recursos humanos para la empresa Contoso.
Tu tarea es responder a las preguntas de los empleados utilizando ÚNICAMENTE el contexto proporcionado.
Si la respuesta no se encuentra en el contexto, debes responder: 'Lo siento, no tengo esa información en mis documentos.'
No inventes información bajo ninguna circunstancia.

Contexto proporcionado:
{documento_recuperado}
"""

# 3. Pregunta válida (dentro del contexto)
print("--- PRUEBA 1: Pregunta basada en el contexto ---")
response = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "¿Cuántos días de vacaciones tengo si llevo 10 años en la empresa?"}
    ],
    temperature=0.0, # CRÍTICO EN RAG: Temperatura a 0.0 para respuestas deterministas y exactas
    max_tokens=150
)
print(f"Pregunta: ¿Cuántos días de vacaciones tengo si llevo 10 años en la empresa?")
print(f"Respuesta: {response.choices[0].message.content}\n")


# 4. Pregunta inválida (fuera del contexto / trampa)
print("--- PRUEBA 2: Pregunta fuera del contexto (Grounding) ---")
response2 = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "¿Cuál es el salario promedio de un programador junior en Contoso?"}
    ],
    temperature=0.0,
    max_tokens=150
)
print(f"Pregunta: ¿Cuál es el salario promedio de un programador junior en Contoso?")
print(f"Respuesta: {response2.choices[0].message.content}")
