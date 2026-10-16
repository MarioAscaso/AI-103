import os
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SimpleField,
    SearchableField,
    SearchField,
    SearchFieldDataType,
    VectorSearch,
    HnswAlgorithmConfiguration,
    VectorSearchProfile,
)
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

# 1. Configuración de Azure OpenAI y Entra ID
endpoint_openai = "https://ascasomario-ai-103-resource.services.ai.azure.com/openai/v1"
deployment_embedding = "text-embedding-3-small"
credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(credential, "https://ai.azure.com/.default")

client_oai = OpenAI(
    base_url=endpoint_openai,
    api_key=token_provider
)

# 2. Configuración de Azure AI Search
endpoint_search = "https://ascasomario-ai103-search.search.windows.net"
index_name = "indice-vacaciones"

print("1. Creando el índice vectorial en Azure AI Search...")
index_client = SearchIndexClient(endpoint=endpoint_search, credential=credential)

# Definimos la estructura de la base de datos (Index)
fields = [
    SimpleField(name="id", type=SearchFieldDataType.String, key=True),
    SearchableField(name="contenido", type=SearchFieldDataType.String),
    SearchField(
        name="vector", 
        type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
        searchable=True, 
        vector_search_dimensions=1536, # text-embedding-3-small usa 1536 dimensiones por defecto
        vector_search_profile_name="mi-perfil-vectorial"
    )
]

# Configuración del algoritmo matemático (HNSW) para buscar distancias entre vectores
vector_search = VectorSearch(
    algorithms=[HnswAlgorithmConfiguration(name="mi-algoritmo-hnsw")],
    profiles=[VectorSearchProfile(name="mi-perfil-vectorial", algorithm_configuration_name="mi-algoritmo-hnsw")]
)

index = SearchIndex(name=index_name, fields=fields, vector_search=vector_search)

try:
    index_client.create_or_update_index(index)
    print("   -> Índice 'indice-vacaciones' listo.")
except Exception as e:
    print(f"Error creando índice: {e}")

# 3. Nuestros documentos fragmentados (Chunks)
documentos = [
    {"id": "doc1", "texto": "Las vacaciones anuales son de 22 días laborables."},
    {"id": "doc2", "texto": "Los empleados con más de 5 años de antigüedad reciben 1 día extra de vacaciones."},
    {"id": "doc3", "texto": "El horario de verano empieza el 1 de julio y termina el 31 de agosto, saliendo a las 15:00."}
]

print("\n2. Vectorizando documentos (OpenAI) y subiéndolos a AI Search...")
search_client = SearchClient(endpoint=endpoint_search, index_name=index_name, credential=credential)

documentos_para_subir = []
for doc in documentos:
    # Usamos nuestro nuevo modelo text-embedding-3-small para convertir el texto en números
    respuesta_embed = client_oai.embeddings.create(input=doc["texto"], model=deployment_embedding)
    vector = respuesta_embed.data[0].embedding
    
    documentos_para_subir.append({
        "id": doc["id"],
        "contenido": doc["texto"],
        "vector": vector
    })

search_client.upload_documents(documents=documentos_para_subir)
print(f"   -> {len(documentos_para_subir)} documentos subidos y vectorizados con éxito.")

# 4. Hacemos la magia: Búsqueda Vectorial
pregunta = "¿Cuántos días de descanso extra tengo por lealtad a la empresa?"
print(f"\n3. Usuario pregunta: '{pregunta}'")

# Primero debemos vectorizar la pregunta del usuario para poder comparar números con números
vector_pregunta = client_oai.embeddings.create(input=pregunta, model=deployment_embedding).data[0].embedding

# Buscamos el documento cuyo vector esté matemáticamente más cerca del vector de la pregunta
consulta_vectorial = VectorizedQuery(vector=vector_pregunta, k_nearest_neighbors=1, fields="vector")
resultados = search_client.search(
    search_text=None,
    vector_queries=[consulta_vectorial],
    select=["id", "contenido"]
)

print("\n--- RESULTADO DE LA BÚSQUEDA VECTORIAL ---")
for resultado in resultados:
    print(f"ID del documento: {resultado['id']}")
    print(f"Score de similitud: {resultado['@search.score']}")
    print(f"Texto extraído para RAG: {resultado['contenido']}")
    
print("\n¡Este es el texto que ahora le pasarías a GPT-4o en el System Prompt!")
