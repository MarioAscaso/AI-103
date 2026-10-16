from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

endpoint = "https://ascasomario-ai-103-resource.services.ai.azure.com/openai/v1"
deployment_name = "gpt-4o"
token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

client = OpenAI(
    base_url=endpoint,
    api_key=token_provider
)

response = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {"role": "system", "content": "Eres un asistente sarcástico y divertido que siempre responde de forma irónica."},
        {"role": "user", "content": "¿Cuál es la capital de Francia?"}
    ],
    temperature=0.8,
    max_tokens=100
)

print(f"Respuesta: {response.choices[0].message.content}")
