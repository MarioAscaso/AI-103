# Guía Maestra de Código Python para el Examen AI-103
**Estrategias, Patrones Canónicos de SDKs y Técnicas de Descarte en Preguntas con Desplegables**

---

## 🎯 Por qué cuestan las preguntas de código y cuál es el "Secreto" de Microsoft

En el examen **AI-103 (Azure AI Apps and Agents Developer Associate)**, las preguntas de rellenar código con desplegables suelen generar inseguridad porque parecen exigir memorizar cientos de líneas de sintaxis de múltiples SDKs en constante evolución.

Sin embargo, **Microsoft nunca evalúa la memorización arbitraria de sintaxis**. El examen sigue una estructura fija predecible basada en **3 reglas de oro**:

1. **La regla de los 3 bloques de llamada**: Casi cualquier fragmento de código de Azure AI se divide en tres pasos idénticos:
   - **Bloque 1: Autenticación / Factoría**: Instanciar el cliente usando `DefaultAzureCredential()` o un método de factoría tipo `from_connection_string(...)`.
   - **Bloque 2: Objeto de Configuración / Petición**: Crear el objeto `*Config` o `*Request` que encapsula parámetros (`SpeechConfig`, `AudioConfig`, `AnalyzeDocumentRequest`, `VectorizedQuery`).
   - **Bloque 3: Ejecución y Espera de Operación Asíncrona**: En operaciones que tardan varios segundos (Document Intelligence, Speech, LLMs), Microsoft siempre exige el método de inicio `begin_*` seguido de `.result()`, o llamadas asíncronas con `.get()`.
2. **Las opciones incorrectas son 'falsos amigos' lógicos**: Microsoft no inventa palabras raras; utiliza nombres plausibles en inglés que suenan correctos pero que no existen en el SDK oficial (por ejemplo: `SpeechRecognizer.recognize_once()` en vez de `recognize_once_async().get()`, o `FoundryHubClient` en vez de `AIProjectClient`).
3. **El alcance (Scope) del Bearer Token es siempre el mismo**: En todas las preguntas de autenticación basada en Microsoft Entra ID para Cognitive Services, el recurso es exactamente `"https://cognitiveservices.azure.com/.default"`.

A continuación se desglosan los **7 patrones de código canónicos** que entran en el examen, con sus desplegables habituales y las trampas de descarte rápido.

---

## 🧩 Patrón 1: Microsoft Foundry y AI Projects (`azure-ai-projects`)

Microsoft Foundry es el núcleo del nuevo examen AI-103. El SDK principal es `azure-ai-projects`.

### El fragmento canónico:
```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

# 1. Factoría de conexión al proyecto
project_client = AIProjectClient.from_connection_string(
    conn_str=cadena_conexion_proyecto,
    credential=DefaultAzureCredential()
)

# 2. Creación de un Agente autónomo con herramientas
agent = project_client.agents.create_agent(
    model="gpt-4o",
    name="agente-soporte",
    instructions="Eres un asistente técnico experto.",
    tools=[{"type": "code_interpreter"}]
)

# 3. Creación de hilo y ejecución
thread = project_client.agents.create_thread()
message = project_client.agents.create_message(
    thread_id=thread.id,
    role="user",
    content="Analiza este balance contable."
)
run = project_client.agents.create_thread_and_run(
    thread_id=thread.id,
    assistant_id=agent.id
)
```

### Dónde están los desplegables típicos y cómo resolverlos:
- **Desplegable de Clase Principal**: Microsoft pondrá a elegir entre `AIProjectClient`, `FoundryHubClient`, `AzureAIClient` y `WorkspaceClient`.
  - *Regla de descarte*: El SDK se llama `azure.ai.projects`, por lo que la clase es **`AIProjectClient`**. (No existe `FoundryClient`).
- **Desplegable de Factoría**: Opciones: `from_connection_string`, `create_from_connection_string`, `connect`, `initialize`.
  - *Regla de descarte*: En la convención de Azure SDK en Python, los clientes que reciben cadenas de conexión siempre usan el método de clase alternativo **`from_connection_string`**.
- **Desplegable de Agentes**: Opciones: `create_thread_and_run`, `start_agent_execution`, `run_thread`, `execute_assistant`.
  - *Regla de descarte*: Sigue la API de Assistants de OpenAI: la operación combinada atómica es **`create_thread_and_run`**.

---

## 🧩 Patrón 2: Semantic Kernel en Python (`semantic_kernel`)

Semantic Kernel conecta modelos fundacionales con código nativo en Python.

### El fragmento canónico:
```python
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.functions import kernel_function, KernelArguments
from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.open_ai import AzureChatPromptExecutionSettings

# 1. Inicializar Kernel y registrar servicio LLM
kernel = Kernel()
kernel.add_service(
    AzureChatCompletion(
        service_id="chat_service",
        deployment_name="gpt-4o",
        endpoint=azure_openai_endpoint,
        api_key=azure_openai_key
    )
)

# 2. Definición de un Plugin con función nativa
class ConversorMoneda:
    @kernel_function(name="convertir_divisa", description="Convierte importe de EUR a USD")
    def convertir(self, cantidad: float) -> float:
        return cantidad * 1.08

# 3. Cargar el plugin en el Kernel
kernel.add_plugin(plugin=ConversorMoneda(), plugin_name="DivisasPlugin")

# 4. Configurar selección automática de funciones (Auto Function Calling)
execution_settings = AzureChatPromptExecutionSettings(
    function_choice_behavior=FunctionChoiceBehavior.Auto()
)

# 5. Invocación de una función
resultado = await kernel.invoke(
    plugin_name="DivisasPlugin",
    function_name="convertir_divisa",
    arguments=KernelArguments(cantidad=150.0)
)
```

### Dónde están los desplegables típicos y cómo resolverlos:
- **Desplegable del Decorador**: Opciones: `@kernel_function`, `@kernel_plugin`, `@sk_function`, `@native_function`.
  - *Regla de descarte*: Los plugins contienen funciones. En la versión actual v1 de Semantic Kernel se utiliza **`@kernel_function`**.
- **Desplegable de Añadir Plugin**: Opciones: `add_plugin`, `register_plugin`, `import_plugin`, `load_plugin`.
  - *Regla de descarte*: En v1, todos los métodos del Kernel usan el prefijo `add_*`: `add_service`, **`add_plugin`**.
- **Desplegable de Auto Tool Calling**: Opciones: `FunctionChoiceBehavior.Auto()`, `ToolCallingMode.Enabled`, `AutoInvoke()`, `FunctionCallPolicy.Always`.
  - *Regla de descarte*: La clase oficial en el conector de Semantic Kernel es **`FunctionChoiceBehavior.Auto()`**.
- **Desplegable de Invocación**: Opciones: `invoke`, `run`, `execute`, `call`.
  - *Regla de descarte*: Siempre es **`await kernel.invoke(...)`**.

---

## 🧩 Patrón 3: Azure AI Speech (`azure.cognitiveservices.speech`)

Es uno de los módulos favoritos de Microsoft para preguntas de completar código. Tienen dos variantes: una sola frase (one-shot) o reconocimiento continuo.

### El fragmento canónico:
```python
import azure.cognitiveservices.speech as speechsdk

# 1. Configuración de Servicio y Audio
speech_config = speechsdk.SpeechConfig(
    subscription="TU_CLAVE", 
    region="westeurope"
)
audio_config = speechsdk.audio.AudioConfig(
    use_default_microphone=True
)

# 2. Instanciación del Reconocedor
recognizer = speechsdk.SpeechRecognizer(
    speech_config=speech_config, 
    audio_config=audio_config
)

# VARIANTE A: Reconocimiento de una sola frase (Short Utterance)
resultado = recognizer.recognize_once_async().get()
if resultado.reason == speechsdk.ResultReason.RecognizedSpeech:
    print(f"Texto reconocido: {resultado.text}")

# VARIANTE B: Reconocimiento continuo para conferencias/dictado
def on_recognized_callback(evt):
    print(f"Frase consolidada: {evt.result.text}")

recognizer.recognized.connect(on_recognized_callback)
recognizer.start_continuous_recognition_async()
# ... detener al terminar ...
# recognizer.stop_continuous_recognition_async()
```

### Dónde están los desplegables típicos y cómo resolverlos:
- **Desplegable de método síncrono/asíncrono**:
  - `recognize_once_async().get()` vs `recognize_once()` vs `recognize()`.
  - *Regla de descarte*: En Python, el SDK de Speech no tiene un método bloqueante simple `recognize_once()`. Utiliza la llamada asíncrona que devuelve un Future y sobre el que se hace **`.get()`**: **`recognizer.recognize_once_async().get()`**.
- **Desplegable de eventos para continuo**:
  - `recognizing` vs `recognized`.
  - *Regla de descarte*:
    - `recognizing`: Evento emitido *mientras el usuario aún está hablando* (resultados parciales/intermedios).
    - **`recognized`**: Evento emitido cuando el usuario hace una pausa y el motor *cierra la frase completa definitiva*.
- **Desplegable de verificación de resultado**:
  - `resultado.reason == speechsdk.ResultReason.RecognizedSpeech`. (No es `status == 'OK'` ni `is_success == True`).

---

## 🧩 Patrón 4: Azure AI Document Intelligence (`azure.ai.documentintelligence`)

Se enfoca en extracción estructurada de documentos mediante modelos preconstruidos (Layout, Read, Invoice).

### El fragmento canónico:
```python
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from azure.core.credentials import AzureKeyCredential

# 1. Cliente
client = DocumentIntelligenceClient(
    endpoint="https://mi-recurso.cognitiveservices.azure.com/",
    credential=AzureKeyCredential("CLAVE")
)

# 2. Llamada asíncrona de larga duración (LRO / Poller)
with open("factura.pdf", "rb") as f:
    poller = client.begin_analyze_document(
        model_id="prebuilt-layout",
        analyze_request=AnalyzeDocumentRequest(bytes_source=f.read())
    )

# 3. Espera del resultado
resultado = poller.result()

# 4. Iteración sobre tablas extraídas
for table in resultado.tables:
    print(f"Tabla con {table.row_count} filas y {table.column_count} columnas")
```

### Dónde están los desplegables típicos y cómo resolverlos:
- **Desplegable de método del cliente**:
  - `begin_analyze_document` vs `analyze_document` vs `start_analysis`.
  - *Regla de descarte*: En todas las APIs de Azure con operaciones de larga duración (LRO) que devuelven un *poller*, el método empieza obligatoriamente por **`begin_*`**: **`begin_analyze_document`**.
- **Desplegable de obtención del resultado**:
  - `poller.result()` vs `poller.wait()` vs `poller.get_data()`.
  - *Regla de descarte*: En Azure Core, para bloquear y esperar el resultado final de un poller se llama a **`.result()`**.
- **Desplegable del parámetro de contenido**:
  - `bytes_source=...` (para bytes locales) o `url_source=...` (para URIs de Blob Storage). Nunca `file_content` ni `document_body`.
- **Desplegable del modelo preconstruido**:
  - `prebuilt-read`: Solo OCR de texto plano.
  - **`prebuilt-layout`**: Texto + Tablas (`tables`) + Estructura de encabezados + Marcas de selección (casillas).
  - `prebuilt-invoice`: Facturas de proveedores (campos clave/valor específicos como importe, IVA, IBAN).

---

## 🧩 Patrón 5: Azure AI Search (Búsqueda Vectorial e Híbrida)

La combinación de búsqueda de texto clásico, vectores de embeddings y re-ranking semántico.

### El fragmento canónico:
```python
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery, QueryType
from azure.core.credentials import AzureKeyCredential

search_client = SearchClient(
    endpoint="https://mi-search.search.windows.net",
    index_name="indice-manuales",
    credential=AzureKeyCredential("CLAVE")
)

# 1. Definición de la consulta vectorial
vector_query = VectorizedQuery(
    vector=embedding_vector_consulta,
    k_nearest_neighbors=5,
    fields="contenido_vector"
)

# 2. Ejecución de búsqueda híbrida con re-ranking semántico
resultados = search_client.search(
    search_text="cómo reiniciar el router",
    vector_queries=[vector_query],
    query_type=QueryType.SEMANTIC,
    semantic_configuration_name="mi-config-semantica",
    select=["id", "titulo", "contenido"]
)

for doc in resultados:
    print(f"[{doc['@search.reranker_score']}] {doc['titulo']}")
```

### Dónde están los desplegables típicos y cómo resolverlos:
- **Desplegable de la consulta vectorial**:
  - `VectorizedQuery` vs `VectorQuery` vs `EmbeddingSearch`.
  - *Regla de descarte*: La clase que toma un vector de números ya computado se llama **`VectorizedQuery`**.
- **Desplegable de vecinos más cercanos**:
  - `k_nearest_neighbors=5` vs `top_k=5` vs `k=5`.
  - *Regla de descarte*: En el SDK de Python de Azure Search es siempre el nombre completo: **`k_nearest_neighbors`**.
- **Desplegable del parámetro en search()**:
  - `vector_queries=[vector_query]`. Observa que es **en plural** y toma una **lista** (`vector_queries=[...]`), porque permite buscar en múltiples campos vectoriales simultáneamente.

---

## 🧩 Patrón 6: Autenticación Segura sin Claves con Microsoft Entra ID

Es una de las directrices principales de seguridad en Azure: prohibir el uso de claves API estáticas en código de producción.

### El fragmento canónico:
```python
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AzureOpenAI

# 1. Obtención del token provider para Cognitive Services
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

# 2. Instanciación del cliente de OpenAI pasando el token provider
client = AzureOpenAI(
    azure_endpoint="https://mi-openai.openai.azure.com/",
    azure_ad_token_provider=token_provider,
    api_version="2024-10-21"
)

# 3. Inferencia de Chat
response = client.chat.completions.create(
    model="gpt-4o",  # deployment_name en Azure OpenAI
    messages=[
        {"role": "system", "content": "Eres un tutor didáctico."},
        {"role": "user", "content": "¿Qué es RAG?"}
    ]
)
```

### Dónde están los desplegables típicos y cómo resolverlos:
- **Desplegable del Scope de Token**:
  - `"https://cognitiveservices.azure.com/.default"` vs `"https://management.azure.com"` vs `"https://openai.azure.com"`.
  - *Regla de descarte*: El plano de datos de todos los servicios de Azure AI utiliza **`https://cognitiveservices.azure.com/.default`**.
- **Desplegable del parámetro en AzureOpenAI**:
  - `azure_ad_token_provider=token_provider` vs `api_key=token_provider` vs `bearer_token=token_provider`.
  - *Regla de descarte*: Cuando pasas una función proveedora de tokens dinámicos de Entra ID, el argumento exacto es **`azure_ad_token_provider`**.

---

## 🧩 Patrón 7: Content Understanding (`azure.ai.contentunderstanding`)

Nuevo servicio de Azure para unificar el análisis de documentos, audio, imágenes y vídeo.

### El fragmento canónico:
```python
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.identity import DefaultAzureCredential

client = ContentUnderstandingClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential()
)

# Iniciar análisis multimodal con el ID del analizador preconfigurado
poller = client.begin_analyze(
    analyzer_id="mi-analizador-contratos",
    inputs=[{"url": "https://storage.blob.core.windows.net/docs/contrato.pdf"}]
)

resultado = poller.result()
print(resultado.contents[0].fields["FechaVencimiento"].value)
```

---

## 📋 Tabla Maestra de Descarte Rápido para el Examen

Usa esta tabla nemotécnica en el momento de leer las opciones de los desplegables:

| Si el código hace... | Desplegable correcto | Trampa habitual a DESCARTAR |
| :--- | :--- | :--- |
| **Conexión a Foundry Project** | `AIProjectClient.from_connection_string` | `FoundryHubClient`, `connect_hub()` |
| **Autenticación sin contraseñas** | `DefaultAzureCredential()` | `AnonymousCredential()`, `SystemIdentityCredential()` |
| **Scope para Azure AI / OpenAI** | `"https://cognitiveservices.azure.com/.default"` | `"https://management.azure.com"`, `"https://openai.com"` |
| **Petición a Document Intelligence** | `client.begin_analyze_document(...)` | `client.analyze_document(...)` (Falta `begin_`) |
| **Esperar resultado de Poller** | `poller.result()` | `poller.wait()`, `poller.get()` |
| **Contenido local para Doc Intel** | `bytes_source=f.read()` | `content=...`, `file_stream=...` |
| **Reconocimiento Speech puntual** | `recognize_once_async().get()` | `recognize_once()`, `recognize_sync()` |
| **Evento frase cerrada Speech** | `recognizer.recognized.connect(...)` | `recognizer.recognizing.connect(...)` (Parcial) |
| **Decorador de función en SK** | `@kernel_function(name=..., description=...)` | `@kernel_plugin`, `@sk_function` |
| **Añadir plugin a Kernel** | `kernel.add_plugin(plugin=..., plugin_name=...)` | `kernel.import_plugin()`, `kernel.register_plugin()` |
| **Invocación en Kernel** | `await kernel.invoke(...)` | `kernel.run()`, `kernel.execute()` |
| **Función automática en SK** | `FunctionChoiceBehavior.Auto()` | `ToolMode.Auto`, `AutoInvokeFunction()` |
| **Vector query en Azure Search** | `VectorizedQuery(vector=..., k_nearest_neighbors=5)` | `VectorQuery`, `top_k=5` |
| **Campo vector queries en Search** | `vector_queries=[vector_query]` (en plural, lista) | `vector_query=vector_query` (singular) |
| **Tipo de consulta semántica** | `query_type=QueryType.SEMANTIC` | `query_type="hybrid"`, `query_type=QueryType.VECTOR` |

---

## 💡 Estrategia Mental durante el Examen

Cuando te enfrentes a una pregunta de código en el examen:
1. **Identifica inmediatamente el SDK**: Mira las líneas de `import` (¿es `azure.ai.projects`?, ¿es `semantic_kernel`?, ¿es `speechsdk`?).
2. **Mira la línea siguiente al desplegable**: 
   - Si la línea siguiente llama a `.result()`, el desplegable **debe ser un método que empiece por `begin_*`**.
   - Si la variable se pasa a un parámetro que pide un diccionario o lista, comprueba los corchetes `[...]`.
3. **Aplica la regla de concordancia de nombres**: En Python SDK de Azure, los nombres de métodos son siempre en minúsculas con guiones bajos (`snake_case`), mientras que las clases son en mayúsculas camel (`CamelCase`). Si el desplegable está tras la palabra `class` o tras un `isinstance`, debe ser `CamelCase`.
