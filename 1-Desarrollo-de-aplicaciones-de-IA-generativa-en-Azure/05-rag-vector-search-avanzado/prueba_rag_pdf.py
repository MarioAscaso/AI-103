import os
import time
from PyPDF2 import PdfReader
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex, SimpleField, SearchableField, SearchField, SearchFieldDataType,
    VectorSearch, HnswAlgorithmConfiguration, VectorSearchProfile
)
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

print("--- INICIANDO RAG CON PDF AVANZADO ---")

# 1. Credenciales y Clientes
credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(credential, "https://ai.azure.com/.default")
client_oai = OpenAI(base_url="https://ascasomario-ai-103-resource.services.ai.azure.com/openai/v1", api_key=token_provider)
endpoint_search = "https://ascasomario-ai103-search.search.windows.net"
index_name = "indice-manual-avanzado"

# 2. Leer el PDF de 8 páginas
print("\n1. Leyendo y fragmentando PDF (Chunking por página)...")
reader = PdfReader("Manual_Corporativo_Avanzado.pdf")
chunks = []
for i, page in enumerate(reader.pages):
    texto = page.extract_text()
    if texto:
        chunks.append({"id": f"pag_{i+1}", "texto": texto})
        print(f"   -> Fragmentada página {i+1} ({len(texto)} caracteres).")

# 3. Crear Índice en Azure AI Search
print("\n2. Preparando Base de Datos Vectorial para 8 páginas...")
index_client = SearchIndexClient(endpoint=endpoint_search, credential=credential)
fields = [
    SimpleField(name="id", type=SearchFieldDataType.String, key=True),
    SearchableField(name="contenido", type=SearchFieldDataType.String),
    SearchField(name="vector", type=SearchFieldDataType.Collection(SearchFieldDataType.Single), searchable=True, vector_search_dimensions=1536, vector_search_profile_name="perfil")
]
vector_search = VectorSearch(
    algorithms=[HnswAlgorithmConfiguration(name="algo")],
    profiles=[VectorSearchProfile(name="perfil", algorithm_configuration_name="algo")]
)
index_client.create_or_update_index(SearchIndex(name=index_name, fields=fields, vector_search=vector_search))

# 4. Vectorizar y Subir
print("\n3. Generando 8 vectores (Embeddings) y subiendo a la nube...")
search_client = SearchClient(endpoint=endpoint_search, index_name=index_name, credential=credential)
docs_to_upload = []
for chunk in chunks:
    vec = client_oai.embeddings.create(input=chunk["texto"], model="text-embedding-3-small").data[0].embedding
    docs_to_upload.append({"id": chunk["id"], "contenido": chunk["texto"], "vector": vec})
    
search_client.upload_documents(documents=docs_to_upload)
print("   -> ¡Subidos! Esperando 4 segundos por la latencia de indexación...")
time.sleep(4) 

# 5. Búsqueda del Usuario (Retrieval) - Pregunta Compleja
pregunta_usuario = "Tengo un viaje a Londres en un vuelo que dura 7 horas. ¿En qué clase debo volar y cuánto me darán de dieta máxima?"
print(f"\n4. Usuario pregunta: '{pregunta_usuario}'")
vec_pregunta = client_oai.embeddings.create(input=pregunta_usuario, model="text-embedding-3-small").data[0].embedding

# Traeremos los 2 mejores fragmentos (Top-K=2) porque la info podría estar repartida
resultados = search_client.search(
    search_text=None,
    vector_queries=[VectorizedQuery(vector=vec_pregunta, k_nearest_neighbors=2, fields="vector")],
    select=["id", "contenido"]
)

contextos = []
print("\n--- Documentos recuperados por Azure AI Search ---")
for res in resultados:
    print(f" -> Recuperado documento: {res['id']}")
    contextos.append(res["contenido"])
contexto_recuperado = "\n\n".join(contextos)

# 6. Generación Final con GPT-4o (Generation)
print("\n5. Consultando a GPT-4o con el contexto inyectado...")
system_prompt = f"""Eres un asistente corporativo de Contoso Global. 
Responde a la pregunta del usuario utilizando SOLO la información proporcionada en el contexto.
Si hay tablas en el contexto, busca la información en ellas.
Si no sabes la respuesta, di que no tienes acceso a esa política.

Contexto:
{contexto_recuperado}
"""

respuesta_final = client_oai.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": pregunta_usuario}
    ],
    temperature=0.0
)

print("\n================ RESPUESTA FINAL ================")
print(respuesta_final.choices[0].message.content)
print("=================================================")
