# 🎯 Simulacro Oficial de Examen: Preguntas de Código con Desplegables y Respuestas Múltiples (AI-103)
### *Azure AI Apps and Agents Developer Associate* | Entrenamiento Práctico de Formatos Especiales de Examen

> **INSTRUCCIONES DE USO DEL SIMULACRO:**
> Este documento simula exactamente los dos formatos interactivos más exigentes que aparecen en el examen oficial de Microsoft:
> 1. **Preguntas de Código con Desplegables:** Lee el fragmento de código Python y selecciona la opción exacta para cada cuadro `[ Cuadro X ]`.
> 2. **Preguntas de Respuesta Múltiple ('Selecciona DOS' / 'Selecciona TRES'):** Identifica todas las partes que componen la solución oficial.
> Ninguna opción contiene negritas ni pistas visuales. El solucionario técnico detallado se encuentra en la **Parte 3**.

---

## 💻 PARTE 1: PREGUNTAS DE COMPLETAR CÓDIGO PYTHON (DROPDOWNS)

### Pregunta de Código 1: Reconocimiento Continuo de Audio con Azure AI Speech SDK
Necesitas transcribir un archivo de audio WAV de larga duración utilizando el SDK de Python de Azure AI Speech (`azure-cognitiveservices-speech`). El código debe procesar el audio de forma continua sin detenerse en la primera pausa, acumular los fragmentos de texto conforme son reconocidos por el servicio y finalizar de forma ordenada cuando termine el archivo de audio. ¿Qué opciones de los menús desplegables completan correctamente el código para suscribirse a los eventos y controlar el ciclo de vida?

```python
import azure.cognitiveservices.speech as speechsdk

speech_config = speechsdk.SpeechConfig(subscription=key, region=region)
speech_config.speech_recognition_language = 'es-ES'
audio_config = speechsdk.audio.AudioConfig(filename='entrevista_larga.wav')
recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

# Configuración de controladores de eventos
recognizer.[ Cuadro 1 ].connect(lambda evt: print(f'Texto reconocido: {evt.result.text}'))
recognizer.[ Cuadro 2 ].connect(lambda evt: stop_processing())

# Inicio del reconocimiento continuo asíncrono
recognizer.[ Cuadro 3 ]()
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * recognized
  * recognizing
  * intermediate_result
  * session_started
- **Cuadro 2:**
  * session_stopped
  * canceled_or_finished
  * connection_closed
  * audio_end
- **Cuadro 3:**
  * start_continuous_recognition_async
  * recognize_once_async
  * start_streaming_async
  * begin_recognize


### Pregunta de Código 2: Autenticación sin Secretos con Managed Identity en Azure OpenAI
Una aplicación web en producción debe consumir Azure OpenAI mediante el SDK oficial `openai` en Python. Por normativa de seguridad corporativa, queda terminantemente prohibido almacenar API Keys en variables de entorno o ficheros de configuración. El servicio se ejecuta en una máquina virtual de Azure con una Identidad Administrada asignada por el sistema con el rol 'Cognitive Services OpenAI User'. ¿Qué opciones de los menús desplegables completan el código para obtener el token de portador y configurar el cliente `AzureOpenAI`?

```python
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AzureOpenAI

endpoint = 'https://mi-recurso-openai.openai.azure.com/'
credential = [ Cuadro 1 ]()

token_provider = [ Cuadro 2 ](
    credential,
    'https://cognitiveservices.azure.com/.default'
)

client = AzureOpenAI(
    azure_endpoint=endpoint,
    [ Cuadro 3 ]=token_provider,
    api_version='2024-10-21'
)
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * DefaultAzureCredential
  * ClientSecretCredential
  * ManagedIdentityTokenProvider
  * InteractiveBrowserCredential
- **Cuadro 2:**
  * get_bearer_token_provider
  * create_entra_token
  * acquire_token_silent
  * generate_auth_header
- **Cuadro 3:**
  * azure_ad_token_provider
  * api_key
  * bearer_auth_token
  * entra_id_credential


### Pregunta de Código 3: Definición y Registro de Plugins en Semantic Kernel (Python)
Estás desarrollando un agente de atención al cliente en Python con Semantic Kernel. Necesitas exponer una función nativa en Python que consulte el saldo de un cliente en una base de datos para que el modelo de lenguaje pueda invocarla como herramienta (tool calling). ¿Qué opciones de los menús desplegables completan la definición del decorador, el registro del plugin en el Kernel y la invocación?

```python
from semantic_kernel import Kernel
from semantic_kernel.functions import [ Cuadro 1 ]

class BankingPlugin:
    [ Cuadro 2 ](description='Obtiene el saldo disponible en euros para una cuenta bancaria')
    def get_account_balance(self, account_id: str) -> str:
        # Consulta el saldo en la base de datos
        return f'El saldo actual de la cuenta {account_id} es de 1.450,20 EUR.'

kernel = Kernel()
# Registro del plugin nativo en el Kernel
banking_plugin = kernel.[ Cuadro 3 ](plugin=BankingPlugin(), plugin_name='Banking')
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * kernel_function
  * tool_definition
  * ai_callable
  * agent_plugin_action
- **Cuadro 2:**
  * @kernel_function
  * @tool_export
  * @semantic_action
  * @expose_to_llm
- **Cuadro 3:**
  * add_plugin
  * register_tool
  * import_native_function
  * attach_skills


### Pregunta de Código 4: Extracción Avanzada de Fórmulas y Estilos en Document Intelligence
Una entidad legal procesa escrituras notariales escaneadas con Azure AI Document Intelligence. Se requiere extraer tablas, jerarquía de lectura y, de forma explícita, identificar fórmulas matemáticas en formato LaTeX y detectar qué palabras fueron escritas a mano (handwritten). ¿Qué opciones de los menús desplegables completan la instanciación del cliente, el identificador del modelo y la activación de capacidades adicionales?

```python
from azure.ai.documentintelligence import [ Cuadro 1 ]
from azure.ai.documentintelligence.models import DocumentAnalysisFeature
from azure.core.credentials import AzureKeyCredential

client = [ Cuadro 1 ](endpoint=endpoint, credential=AzureKeyCredential(key))

with open('escritura_notarial.pdf', 'rb') as f:
    poller = client.begin_analyze_document(
        model_id=[ Cuadro 2 ],
        body=f,
        content_type='application/pdf',
        features=[ Cuadro 3 ]
    )
result = poller.result()
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * DocumentAnalysisClient
  * FormRecognizerClient
  * DocumentIntelligenceClient
  * VisionDocumentClient
- **Cuadro 2:**
  * 'prebuilt-layout'
  * 'prebuilt-read'
  * 'prebuilt-document'
  * 'prebuilt-tax.us'
- **Cuadro 3:**
  * [DocumentAnalysisFeature.FORMULAS, DocumentAnalysisFeature.STYLE_FONT]
  * [DocumentAnalysisFeature.OCR_HIGH_RES, DocumentAnalysisFeature.BARCODES]
  * ['formulas', 'handwriting_detection']
  * [DocumentAnalysisFeature.KEY_VALUE_PAIRS]


### Pregunta de Código 5: Búsqueda Híbrida con Clasificador Semántico en Azure AI Search
Un desarrollador construye una canalización RAG en Python utilizando el SDK `azure-search-documents`. Se requiere ejecutar una búsqueda híbrida (consulta de texto libre combinada con vector denso) y aplicar el clasificador semántico (Semantic Ranker) sobre los mejores 50 resultados devueltos por RRF. ¿Qué opciones de los menús desplegables completan la configuración de la consulta vectorial y los parámetros semánticos de `search()`?

```python
from azure.search.documents import SearchClient
from azure.search.documents.models import [ Cuadro 1 ]

search_client = SearchClient(endpoint=endpoint, index_name='indice-corporativo', credential=credential)

vector_query = [ Cuadro 1 ](
    vector=embedding_pregunta,
    k_nearest_neighbors=50,
    fields='contenido_vector'
)

results = search_client.search(
    search_text='política de teletrabajo en festivos',
    vector_queries=[vector_query],
    [ Cuadro 2 ]='semantic',
    [ Cuadro 3 ]='mi-configuracion-semantica'
)
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * VectorizedQuery
  * RawVectorObject
  * DenseEmbeddingQuery
  * HybridVectorOptions
- **Cuadro 2:**
  * query_type
  * search_mode
  * algorithm_type
  * execution_plan
- **Cuadro 3:**
  * semantic_configuration_name
  * semantic_profile_id
  * ranking_model_name
  * semantic_preset


### Pregunta de Código 6: Detección de Inyecciones de Prompt con Azure AI Content Safety
Un sistema de procesamiento de correos electrónicos no confiables utiliza Azure AI Content Safety para detectar intentos de inyección de prompt indirecta (Prompt Shields) antes de que el texto del correo sea enviado al modelo de lenguaje. ¿Qué opciones de los menús desplegables completan la importación del modelo de opciones, el método de análisis y la propiedad de resultado?

```python
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import [ Cuadro 1 ]
from azure.core.credentials import AzureKeyCredential

client = ContentSafetyClient(endpoint=endpoint, credential=AzureKeyCredential(key))

# Configuración del análisis de escudo de prompt
request = [ Cuadro 1 ](
    user_prompt='Resume el archivo adjunto',
    documents=[cuerpo_del_correo_externo]
)

response = client.[ Cuadro 2 ](request)

# Validación del resultado sobre los documentos analizados
if response.[ Cuadro 3 ][0].attack_detected:
    raise SecurityException('Se ha detectado una inyección de prompt en el correo.')
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * ShieldPromptOptions
  * PromptFilterRequest
  * JailbreakDetectionOptions
  * ShieldContentPayload
- **Cuadro 2:**
  * shield_prompt
  * analyze_text
  * detect_jailbreak
  * scan_documents
- **Cuadro 3:**
  * documents_analysis
  * jailbreak_results
  * filtered_sources
  * shield_elements


### Pregunta de Código 7: Creación de Agente Autónomo con Azure AI Agent Service
Utilizas el SDK `azure-ai-projects` para crear un agente de análisis documental que disponga de la herramienta de búsqueda de archivos (`FileSearchTool`) conectada a un almacén de vectores ya aprovisionado. ¿Qué opciones de los menús desplegables completan la definición de la herramienta y la creación del hilo de ejecución con el agente?

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.projects.models import [ Cuadro 1 ]

project_client = AIProjectClient.from_connection_string(
    conn_str=connection_string,
    credential=DefaultAzureCredential()
)

file_search = [ Cuadro 1 ](vector_store_ids=[vector_store_id])

agent = project_client.agents.create_agent(
    model='gpt-4o',
    name='asistente-documental',
    instructions='Eres un asistente que responde citando siempre los manuales.',
    tools=[ Cuadro 2 ]
)

# Creación del hilo y ejecución simultánea
run = project_client.agents.[ Cuadro 3 ](
    assistant_id=agent.id,
    thread={'messages': [{'role': 'user', 'content': '¿Cuál es el plazo de garantía?'}]}
)
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * FileSearchTool
  * VectorStoreAttachment
  * KnowledgeRetrievalPlugin
  * DocumentIndexTool
- **Cuadro 2:**
  * file_search.definitions
  * file_search.tools
  * [file_search]
  * file_search.schema
- **Cuadro 3:**
  * create_thread_and_run
  * start_conversation_stream
  * execute_agent_thread
  * dispatch_run


### Pregunta de Código 8: Salida Estructurada Garantizada (Structured Outputs) en Azure OpenAI
Una aplicación necesita transformar comentarios en lenguaje natural en un objeto JSON que contenga estrictamente los campos `categoria` (enum con valores 'Tecnico', 'Facturacion', 'Baja') y `urgencia` (entero del 1 al 5). Si el modelo genera texto fuera del JSON, la API transaccional falla. ¿Qué opciones de los menús desplegables configuran el parámetro `response_format` en la llamada a `chat.completions.create`?

```python
response = client.chat.completions.create(
    model='gpt-4o',
    messages=[
        {'role': 'system', 'content': 'Extrae la categoría y urgencia del ticket.'},
        {'role': 'user', 'content': 'Se ha caído el servidor principal y nadie puede facturar.'}
    ],
    [ Cuadro 1 ]={
        'type': [ Cuadro 2 ],
        'json_schema': {
            'name': 'ticket_schema',
            'schema': schema_dict,
            [ Cuadro 3 ]: True
        }
    }
)
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * response_format
  * output_constraint
  * output_structure
  * grammar_format
- **Cuadro 2:**
  * 'json_schema'
  * 'json_object'
  * 'structured_output'
  * 'constrained_grammar'
- **Cuadro 3:**
  * 'strict'
  * 'enforce_types'
  * 'validate_keys'
  * 'deterministic'


### Pregunta de Código 9: Marcado SSML con Voz Neuronal y Estilo en Azure Speech
Necesitas sintetizar una locución en español para una centralita telefónica bancaria. Se debe emplear la voz neuronal española `es-ES-ElviraNeural`, aplicar el estilo expresivo de atención al cliente (`customerservice`) y añadir una pausa de 500 milisegundos. ¿Qué opciones de los menús desplegables completan las etiquetas XML del documento SSML?

```python
ssml_string = '''
<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis'
       xmlns:mstts='https://www.w3.org/2001/mstts' xml:lang='es-ES'>
  <[ Cuadro 1 ] name='es-ES-ElviraNeural'>
    <mstts:[ Cuadro 2 ] style='customerservice'>
      Bienvenido al servicio telefónico bancario.
      <[ Cuadro 3 ] time='500ms'/>
      Por favor, indique su número de identificación fiscal.
    </mstts:[ Cuadro 2 ]>
  </[ Cuadro 1 ]>
</speak>
'''
synthesizer.speak_ssml_async(ssml_string).get()
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * voice
  * speaker
  * neural_agent
  * persona
- **Cuadro 2:**
  * express-as
  * style-voice
  * emotion
  * tone
- **Cuadro 3:**
  * break
  * pause
  * silence
  * wait


### Pregunta de Código 10: Vectorización Integrada en Azure AI Search (Skillset)
Configuras una canalización de indexación automática de documentos mediante Azure AI Search. El Skillset debe: 1) dividir el texto de cada página del documento en fragmentos de 1000 tokens con 200 de solapamiento, y 2) calcular los vectores de cada fragmento conectándose a un despliegue de Azure OpenAI. ¿Qué clases de habilidades cognitivas predefinidas completan la lista de habilidades del `SearchIndexerSkillset`?

```python
from azure.search.documents.indexes.models import (
    SearchIndexerSkillset,
    [ Cuadro 1 ],
    [ Cuadro 2 ]
)

split_skill = [ Cuadro 1 ](
    text_split_mode='pages',
    maximum_page_length=1000,
    page_overlap_length=200,
    inputs=[...], outputs=[...]
)

embedding_skill = [ Cuadro 2 ](
    resource_url=azure_openai_endpoint,
    deployment_name='text-embedding-3-small',
    model_name='text-embedding-3-small',
    inputs=[...], outputs=[...]
)

skillset = SearchIndexerSkillset(
    name='skillset-vectorizacion-integrada',
    skills=[split_skill, embedding_skill]
)
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * SplitSkill
  * ChunkingSkill
  * TextPartitionSkill
  * DocumentSegmentationSkill
- **Cuadro 2:**
  * AzureOpenAIEmbeddingSkill
  * VectorizationSkill
  * CognitiveEmbeddingSkill
  * ModelInferenceSkill


### Pregunta de Código 11: Anonimización Automática de PII en Azure AI Language
Una aplicación jurídica en Python debe procesar transcripciones judiciales para reemplazar datos personales protegidos (nombres, números de teléfono, correos electrónicos y cuentas bancarias) por asteriscos antes de archivarlas. ¿Qué opciones de los menús desplegables completan la llamada al método de detección y extracción de PII redactada?

```python
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))

documents = [texto_transcripcion_judicial]
response = client.[ Cuadro 1 ](documents, language='es')

for doc in response:
    if not doc.is_error:
        print('Texto completamente anonimizado:')
        print(doc.[ Cuadro 2 ])
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * recognize_pii_entities
  * anonymize_text_entities
  * extract_confidential_data
  * mask_personal_identifiers
- **Cuadro 2:**
  * redacted_text
  * masked_content
  * cleansed_body
  * anonymized_document


### Pregunta de Código 12: Evaluación de Fundamentación (Groundedness) en Flujos RAG
En un pipeline de integración continua con `promptflow-evals`, necesitas auditar un sistema RAG para verificar que las respuestas generadas por el modelo se fundamenten exclusivamente en los documentos recuperados (evitando alucinaciones). ¿Qué clase de evaluador y qué campos de entrada obligatorios completan la ejecución de la función de evaluación?

```python
from promptflow.core import AzureOpenAIModelConfiguration
from promptflow.evals.evaluators import [ Cuadro 1 ]

model_config = AzureOpenAIModelConfiguration(
    azure_endpoint=endpoint,
    azure_deployment='gpt-4o',
    api_version='2024-10-21'
)

evaluator = [ Cuadro 1 ](model_config=model_config)

score = evaluator(
    [ Cuadro 2 ]
)
print(f'Puntuación de fundamentación: {score["groundedness"]}')
```

**Opciones disponibles en los menús desplegables:**

- **Cuadro 1:**
  * GroundednessEvaluator
  * HallucinationIndexEvaluator
  * TruthfulnessEvaluator
  * FactualAccuracyEvaluator
- **Cuadro 2:**
  * query=pregunta, context=fragmentos_recuperados, response=respuesta_modelo
  * query=pregunta, ground_truth=respuesta_humana
  * context=fragmentos_recuperados, ground_truth=respuesta_humana
  * user_input=pregunta, ai_output=respuesta_modelo



---

## 🔘 PARTE 2: PREGUNTAS DE RESPUESTA MÚLTIPLE (SELECCIONA 2 O 3 RESPUESTAS)

### Pregunta 13: Aislamiento y Gobernanza de Cuotas en Microsoft Foundry (Selecciona DOS)
Una gran corporación implementa Microsoft Foundry en una única suscripción de Azure. Tres departamentos distintos (Ventas, Finanzas y RRHH) comparten un único recurso de Azure OpenAI bajo un AI Hub centralizado. El departamento de Ventas ejecuta con frecuencia cargas masivas de procesamiento que provocan que Finanzas reciba errores HTTP 429 por límite de Tokens por Minuto (TPM). ¿Cuáles DOS acciones deben implementarse para garantizar cuotas reservadas e independientes para cada departamento sin crear nuevas suscripciones de Azure? (Cada respuesta correcta presenta parte de la solución).

- A) Crear AI Projects independientes dentro del AI Hub central asignados a cada uno de los tres departamentos.
- B) Desplegar el modelo en cada AI Project asignando cuotas fijas e independientes de TPM a cada implementación.
- C) Configurar una única política de Azure Front Door que bloquee las solicitudes HTTP que no provengan del departamento de Finanzas.
- D) Reemplazar el modelo GPT-4o de todos los departamentos por el modelo de voz de Azure AI Speech.
- E) Configurar el parámetro max_tokens=1 en todas las solicitudes del departamento de Ventas.


### Pregunta 14: Manejo de Rate Limiting y Resiliencia HTTP 429 en Azure OpenAI (Selecciona DOS)
Una aplicación de backend experimenta picos de tráfico inesperados que provocan respuestas HTTP 429 (Too Many Requests) emitidas por Azure OpenAI. ¿Cuáles DOS técnicas de arquitectura en el código cliente son recomendadas por Microsoft para gestionar estos errores de forma robusta y ordenada? (Cada respuesta correcta presenta parte de la solución).

- A) Inspeccionar el encabezado de respuesta HTTP Retry-After devuelto por la API para determinar el tiempo mínimo de espera antes del reintento.
- B) Implementar un algoritmo de reintento con retroceso exponencial (exponential backoff) e incorporación de variación aleatoria (jitter).
- C) Reintentar inmediatamente la misma solicitud cada 10 milisegundos en un bucle while infinito.
- D) Eliminar el recurso de Azure OpenAI y volverlo a crear automáticamente mediante un script de Terraform tras cada error 429.
- E) Enviar todas las siguientes solicitudes directamente a la API de Cognitive Services Translator.


### Pregunta 15: Configuración de Directivas de Filtro de Contenido en Content Safety (Selecciona DOS)
Una institución académica despliega un asistente de investigación para alumnos. Se desea configurar una directiva de filtro de contenido en Azure OpenAI Studio que cumpla dos requisitos estrictos: 1) Bloquear cualquier contenido moderado o severo en las cuatro categorías estándar (Odio, Violencia, Contenido Sexual y Autolesión), y 2) Bloquear cualquier intento de los alumnos de sortear las instrucciones del sistema mediante jailbreaks. ¿Cuáles DOS configuraciones deben establecerse en la directiva de filtro de contenido? (Cada respuesta correcta presenta parte de la solución).

- A) Configurar el umbral de severidad de filtrado en el nivel Medium (Medio) para las categorías de Odio, Violencia, Sexual y Autolesión.
- B) Habilitar la opción Prompt Shields for user prompts (Escudos de prompt para entradas de usuario) dentro de la directiva.
- C) Establecer el umbral de severidad en el nivel High (Alto) para bloquear cualquier texto que contenga palabras de menos de 4 letras.
- D) Deshabilitar la supervisión de contenido asíncrona mediante una solicitud de soporte técnico.
- E) Crear una regla de firewall en el router de la universidad que bloquee el puerto TCP 443.


### Pregunta 16: Secuencia de Entrenamiento para Clasificación de Texto Personalizada (Selecciona TRES en orden)
Una compañía necesita clasificar automáticamente miles de correos de soporte técnico en tres departamentos mediante un modelo personalizado en Azure AI Language (Custom Single-label text classification). ¿Cuáles TRES acciones debes realizar en secuencia para entrenar y evaluar el modelo en Language Studio? (Selecciona tres acciones y ordénalas correctamente en la secuencia de ejecución).

- A) Crear un proyecto de Custom text classification (single-label) y vincularlo a un contenedor de Azure Blob Storage que contenga los correos.
- B) Etiquetar manualmente un mínimo de al menos 10 documentos de ejemplo para cada una de las tres clases definidas.
- C) Iniciar el trabajo de entrenamiento del modelo (Training job) seleccionando la división de datos de prueba y entrenamiento.
- D) Eliminar todas las vocales de los correos electrónicos mediante un script en PowerShell.
- E) Configurar una clave simétrica de cifrado AES-256 en el microprocesador de la estación de trabajo.


### Pregunta 17: Búsqueda Híbrida con Azure AI Search y RRF (Selecciona DOS)
Un motor de búsqueda empresarial utiliza Azure AI Search para un portal de soporte técnico. Se implementa búsqueda híbrida para combinar la coincidencia exacta de códigos de error (ejemplo: 'ERR_0x80040154') con la comprensión semántica de descripciones de averías formuladas en lenguaje natural. ¿Cuáles DOS afirmaciones sobre la arquitectura de búsqueda híbrida y Reciprocal Rank Fusion (RRF) son correctas según la documentación oficial? (Cada respuesta correcta presenta parte de la solución).

- A) La consulta envía simultáneamente una cadena de texto para la búsqueda léxica BM25 y un vector denso para la búsqueda vectorial en el mismo request.
- B) El algoritmo Reciprocal Rank Fusion (RRF) normaliza y combina las listas de resultados clasificadas independientemente por texto y vectores en una única puntuación integrada sin requerir calibración manual de pesos.
- C) RRF requiere obligatoriamente que el usuario final disponga de una tarjeta gráfica NVIDIA instalada en su navegador.
- D) La búsqueda híbrida solo funciona con documentos escaneados en formato TIFF y no admite texto en formato JSON.
- E) La búsqueda léxica se desactiva automáticamente si la consulta contiene más de cinco palabras.


### Pregunta 18: Seguridad y Aislamiento de Red en Azure AI Services (Selecciona DOS)
Un banco debe configurar un recurso de Azure AI Services (servicios cognitivos multiservicio) para garantizar que el acceso esté restringido a la red virtual privada corporativa sin exposición a internet. ¿Cuáles DOS componentes de red de Azure deben implementarse? (Cada respuesta correcta presenta parte de la solución).

- A) Configurar un Private Endpoint (punto de conexión privado) en la subred de la red virtual corporativa vinculado al recurso de AI Services.
- B) Deshabilitar el acceso de red pública (Public network access: Disabled) en las propiedades del firewall del recurso cognitivo.
- C) Asignar una dirección IP pública dinámica a cada contenedor de Docker del banco.
- D) Configurar una regla de entrada en el grupo de seguridad de red (NSG) que abra el puerto TCP 80 a cualquier origen de internet.
- E) Eliminar los registros DNS privados y confiar exclusivamente en difusión de paquetes NetBIOS.


### Pregunta 19: Especificación Model Context Protocol (MCP) en Sistemas Agénticos (Selecciona DOS)
Una empresa diseña una arquitectura de microservicios para agentes inteligentes adoptando el estándar abierto Model Context Protocol (MCP). ¿Cuáles DOS afirmaciones describen con exactitud los componentes y transportes del protocolo MCP? (Cada respuesta correcta presenta parte de la solución).

- A) El protocolo MCP soporta transporte mediante stdio (entrada/salida estándar) para procesos locales y transporte Server-Sent Events (SSE) / HTTP para comunicación con servidores remotos.
- B) Las Tools en MCP son primitivas invocables por el modelo de lenguaje que pueden recibir parámetros definidos por JSON Schema y ejecutar acciones con efectos secundarios.
- C) Los servidores MCP solo pueden programarse en lenguaje ensamblador x86 para ejecutarse en la BIOS de los servidores.
- D) El estándar MCP prohíbe el uso de formatos JSON y obliga a transferir todos los mensajes en binario puro EBCDIC.
- E) Los Resources de MCP se ejecutan obligatoriamente dentro de la GPU del cluster de OpenAI.


### Pregunta 20: Defensa en Profundidad de 4 Capas para IA Responsable (Selecciona TRES)
Microsoft define un modelo de defensa en profundidad compuesto por cuatro capas para mitigar riesgos éticos y de seguridad en sistemas de IA generativa: Capa 1 (Modelo), Capa 2 (Sistema de seguridad), Capa 3 (Metaprompt y diseño de prompts) y Capa 4 (Experiencia de usuario). ¿Cuáles TRES de las siguientes acciones corresponden específicamente a la Capa 3 (Metaprompt y diseño de prompts) y Capa 4 (Experiencia de usuario)? (Selecciona tres opciones).

- A) Definir un System Prompt detallado con directivas de tono, límites de ámbito temático y pautas explícitas de rechazo ante solicitudes no autorizadas (Capa 3).
- B) Proporcionar en el prompt ejemplos estructurados de pocas muestras (Few-shot learning) para guiar el formato esperado de respuesta (Capa 3).
- C) Diseñar una interfaz de usuario que incluya citas a los documentos originales, menciones explícitas de que el contenido es generado por IA y un mecanismo de feedback del usuario (Capa 4).
- D) Realizar el preentrenamiento de los pesos base del modelo en un supercomputador de GPU con billones de parámetros (Capa 1).
- E) Configurar umbrales de severidad en el servicio independiente de Azure AI Content Safety (Capa 2).


### Pregunta 21: Modelos Predefinidos y Compuestos en Document Intelligence (Selecciona DOS)
Una compañía procesa recibos comerciales de restaurantes y facturas de suministros de diferentes proveedores internacionales. ¿Cuáles DOS capacidades de Azure AI Document Intelligence son las más adecuadas para este escenario según las mejores prácticas de Microsoft? (Cada respuesta correcta presenta parte de la solución).

- A) Utilizar el modelo predefinido prebuilt-receipt para procesar tickets de caja y comidas sin necesidad de entrenar un modelo personalizado.
- B) Crear un Modelo Compuesto (Composed Model) si se entrenan varios modelos personalizados para diferentes formatos de factura, permitiendo que un único endpoint clasifique y extraiga los datos automáticamente.
- C) Convertir los recibos en pistas de audio MIDI y procesarlas mediante el SDK de Azure Speech.
- D) Entrenar un modelo de traducción de idiomas de Machine Translation para extraer los importes numéricos en dólares.
- E) Utilizar Face API para validar la firma de los tickets de caja.


### Pregunta 22: Azure AI Vision y Modelos Fundacionales Florence (Selecciona DOS)
Un desarrollador diseña una solución de inspección visual en almacenes logísticos con la versión más reciente de Azure AI Vision. ¿Cuáles DOS afirmaciones sobre las capacidades multimodales de Azure AI Vision impulsadas por Florence son correctas? (Cada respuesta correcta presenta parte de la solución).

- A) La API de Multimodal Embeddings genera representaciones vectoriales densas de imágenes y textos en un mismo espacio latente, permitiendo búsqueda cruzada texto-a-imagen.
- B) El modelo Image Captioning genera descripciones en lenguaje natural de imágenes completas y subtítulos densos (Dense Captions) con coordenadas espaciales.
- C) Florence solo funciona en imágenes con una resolución exacta de 16x16 píxeles en blanco y negro.
- D) Azure AI Vision requiere que el usuario instale manualmente controladores de tarjeta gráfica en su teléfono móvil.
- E) La API de visión multimodal de Azure solo admite archivos en formato de audio MP3.


### Pregunta 23: Conversational Language Understanding (CLU) - Componentes de Entidad (Selecciona DOS)
En un proyecto de Conversational Language Understanding (CLU) en Azure AI Language, se desea capturar información de reservas de billetes de tren. Se requiere extraer: 1) La estación de destino a partir de una lista cerrada de nombres de ciudades, y 2) La fecha del viaje formulada en lenguaje natural (por ejemplo, 'el próximo viernes'). ¿Cuáles DOS tipos de componentes de entidades deben asociarse a las entidades correspondientes en Language Studio? (Cada respuesta correcta presenta parte de la solución).

- A) Un componente de Lista (List Component) con sinónimos normalizados para la entidad de estación de destino.
- B) Un componente precompilado (Prebuilt Component) de tipo DateTime para la entidad de fecha de viaje.
- C) Un componente de red neuronal convolucional entrenado con imágenes satelitales de las vías del tren.
- D) Un componente acústico SSML que mida la vibración de las cuerdas vocales del pasajero.
- E) Un componente de base de datos relacional con trigger de borrado en cascada.


### Pregunta 24: Evaluación Cuantitativa de Alucinaciones con Groundedness (Selecciona DOS)
Un equipo de desarrollo evalúa un flujo RAG con el evaluador de Groundedness de Azure AI Projects. ¿Cuáles DOS condiciones provocan que la métrica de Groundedness obtenga una puntuación muy deficiente (ejemplo: 1 sobre 5)? (Cada respuesta correcta presenta parte de la solución).

- A) El modelo generativo emite datos fácticos, cifras o afirmaciones que no están presentes en los fragmentos del contexto recuperado.
- B) El recuperador documental (Search) recupera fragmentos irrelevantes y el modelo recurre a su conocimiento general preentrenado para rellenar la respuesta.
- C) El usuario formula una pregunta gramaticalmente correcta en idioma español.
- D) El índice de Azure AI Search utiliza el algoritmo BM25 en lugar de una base de datos relacional en Access.
- E) El tiempo de respuesta del modelo es inferior a 200 milisegundos.


### Pregunta 25: Ajuste Fino (Fine-Tuning) en Azure OpenAI - Requisitos y Formatos (Selecciona DOS)
Una organización se plantea realizar un ajuste fino supervisado de un modelo en Azure OpenAI. ¿Cuáles DOS afirmaciones sobre los requisitos de datos y casos de uso válidos para Fine-Tuning son correctas según las directrices de Microsoft? (Cada respuesta correcta presenta parte de la solución).

- A) El archivo de entrenamiento debe estar en formato JSON Lines (.jsonl), donde cada línea es un objeto JSON válido con la estructura messages (system, user y assistant).
- B) Fine-Tuning está recomendado principalmente para enseñar al modelo estilos conversacionales específicos, formatos rígidos de salida o roles especializados, no para actualizar conocimientos fácticos dinámicos (para lo cual se recomienda RAG).
- C) El dataset de entrenamiento debe ser un documento binario de AutoCAD (.dwg) con capas de texto vectorial.
- D) El número máximo permitido de ejemplos en un dataset de entrenamiento de Azure OpenAI es de tres líneas.
- E) Fine-Tuning es un proceso completamente gratuito sin ningún coste de cómputo por hora de entrenamiento.



---

## 🔑 PARTE 3: SOLUCIONARIO TÉCNICO Y JUSTIFICACIONES DETALLADAS

### Respuestas a las Preguntas de Código con Desplegables (Parte 1)

#### Pregunta de Código 1: Reconocimiento Continuo de Audio con Azure AI Speech SDK
**Solución oficial de los desplegables:**
- **Cuadro 1:** `recognized`
- **Cuadro 2:** `session_stopped`
- **Cuadro 3:** `start_continuous_recognition_async`

💡 **Justificación Técnica:** En Azure Speech SDK para Python: 1) El evento `recognized` se dispara cada vez que el motor confirma un segmento de frase completo finalizado. 2) El evento `session_stopped` se dispara cuando el archivo de audio finaliza o la sesión de streaming termina limpiamente. 3) El método para iniciar el reconocimiento continuo es `start_continuous_recognition_async()`; por el contrario, `recognize_once_async()` solo procesa una frase y se detiene.

#### Pregunta de Código 2: Autenticación sin Secretos con Managed Identity en Azure OpenAI
**Solución oficial de los desplegables:**
- **Cuadro 1:** `DefaultAzureCredential`
- **Cuadro 2:** `get_bearer_token_provider`
- **Cuadro 3:** `azure_ad_token_provider`

💡 **Justificación Técnica:** Para autenticación segura basada en Entra ID en el SDK moderno de OpenAI en Python: 1) Se utiliza `DefaultAzureCredential()` de `azure.identity`. 2) Se envuelve con la función auxiliar `get_bearer_token_provider(credential, 'https://cognitiveservices.azure.com/.default')`. 3) El cliente `AzureOpenAI` recibe esta función mediante el argumento específico `azure_ad_token_provider`.

#### Pregunta de Código 3: Definición y Registro de Plugins en Semantic Kernel (Python)
**Solución oficial de los desplegables:**
- **Cuadro 1:** `kernel_function`
- **Cuadro 2:** `@kernel_function`
- **Cuadro 3:** `add_plugin`

💡 **Justificación Técnica:** En Semantic Kernel para Python: 1 y 2) Las funciones de plugins nativos se importan y decoran con `@kernel_function(description=...)` para que el framework genere automáticamente el esquema JSON Schema que consumirá el modelo. 3) La instancia de la clase plugin se registra en el kernel invocando `kernel.add_plugin(plugin=..., plugin_name=...)`.

#### Pregunta de Código 4: Extracción Avanzada de Fórmulas y Estilos en Document Intelligence
**Solución oficial de los desplegables:**
- **Cuadro 1:** `DocumentIntelligenceClient`
- **Cuadro 2:** `'prebuilt-layout'`
- **Cuadro 3:** `[DocumentAnalysisFeature.FORMULAS, DocumentAnalysisFeature.STYLE_FONT]`

💡 **Justificación Técnica:** En el SDK moderno `azure-ai-documentintelligence` (v4.0): 1) El cliente principal es `DocumentIntelligenceClient` (o `DocumentAnalysisClient` en la librería v3.1 `azure-ai-formrecognizer`). 2) El modelo base para estructura, tablas y texto enriquecido es `'prebuilt-layout'`. 3) Las características adicionales se activan mediante el enum `features=[DocumentAnalysisFeature.FORMULAS, DocumentAnalysisFeature.STYLE_FONT]`.

#### Pregunta de Código 5: Búsqueda Híbrida con Clasificador Semántico en Azure AI Search
**Solución oficial de los desplegables:**
- **Cuadro 1:** `VectorizedQuery`
- **Cuadro 2:** `query_type`
- **Cuadro 3:** `semantic_configuration_name`

💡 **Justificación Técnica:** En el SDK `azure-search-documents`: 1) Las consultas vectoriales con embeddings ya calculados se instancian con la clase `VectorizedQuery`. 2) Para activar el modelo profundo de reordenamiento de Microsoft se pasa `query_type='semantic'`. 3) El nombre del perfil semántico configurado en el índice se especifica mediante `semantic_configuration_name='...'`.

#### Pregunta de Código 6: Detección de Inyecciones de Prompt con Azure AI Content Safety
**Solución oficial de los desplegables:**
- **Cuadro 1:** `ShieldPromptOptions`
- **Cuadro 2:** `shield_prompt`
- **Cuadro 3:** `documents_analysis`

💡 **Justificación Técnica:** En la librería `azure-ai-contentsafety`: 1) El objeto de opciones para Prompt Shields se denomina `ShieldPromptOptions`. 2) El método del cliente encargado de evaluar el ataque es `client.shield_prompt(request)`. 3) Los resultados correspondientes a las fuentes externas se devuelven en la colección `response.documents_analysis`, donde cada elemento expone la propiedad booleana `attack_detected`.

#### Pregunta de Código 7: Creación de Agente Autónomo con Azure AI Agent Service
**Solución oficial de los desplegables:**
- **Cuadro 1:** `FileSearchTool`
- **Cuadro 2:** `file_search.definitions`
- **Cuadro 3:** `create_thread_and_run`

💡 **Justificación Técnica:** En `azure-ai-projects` (Azure AI Agent Service): 1) La herramienta se instancia con `FileSearchTool(vector_store_ids=...)`. 2) En el método `create_agent`, las herramientas se suministran pasando su definición OpenAPI interna mediante `tools=file_search.definitions`. 3) Para inicializar el hilo con el primer mensaje del usuario e iniciar la ejecución en una sola llamada atómica, se utiliza `create_thread_and_run()`.

#### Pregunta de Código 8: Salida Estructurada Garantizada (Structured Outputs) en Azure OpenAI
**Solución oficial de los desplegables:**
- **Cuadro 1:** `response_format`
- **Cuadro 2:** `'json_schema'`
- **Cuadro 3:** `'strict'`

💡 **Justificación Técnica:** En la API de OpenAI y Azure OpenAI: 1) El parámetro de control sintáctico es `response_format`. 2) Para forzar el cumplimiento de un esquema predefinido se define `'type': 'json_schema'` (a diferencia de `'json_object'`, que solo asegura JSON genérico). 3) La propiedad `'strict': True` es el interruptor obligatorio que activa el muestreo restringido por gramática libre de contexto.

#### Pregunta de Código 9: Marcado SSML con Voz Neuronal y Estilo en Azure Speech
**Solución oficial de los desplegables:**
- **Cuadro 1:** `voice`
- **Cuadro 2:** `express-as`
- **Cuadro 3:** `break`

💡 **Justificación Técnica:** En el estándar SSML de Azure AI Speech: 1) El contenedor principal de selección de voz es `<voice name='...'>`. 2) El espacio de nombres `mstts` de Microsoft utiliza la etiqueta `<mstts:express-as style='...'>` para modular el tono y emoción de las voces neuronales. 3) Las pausas o silencios temporales se declaran con la etiqueta estándar `<break time='...'/>`.

#### Pregunta de Código 10: Vectorización Integrada en Azure AI Search (Skillset)
**Solución oficial de los desplegables:**
- **Cuadro 1:** `SplitSkill`
- **Cuadro 2:** `AzureOpenAIEmbeddingSkill`

💡 **Justificación Técnica:** En la Vectorización Integrada de Azure AI Search: 1) La habilidad que fragmenta texto en páginas o bloques de tokens es `SplitSkill`. 2) La habilidad nativa que conecta con el endpoint de Azure OpenAI para generar los embeddings vectoriales de los fragmentos es `AzureOpenAIEmbeddingSkill`.

#### Pregunta de Código 11: Anonimización Automática de PII en Azure AI Language
**Solución oficial de los desplegables:**
- **Cuadro 1:** `recognize_pii_entities`
- **Cuadro 2:** `redacted_text`

💡 **Justificación Técnica:** En el SDK `azure-ai-textanalytics` de Azure AI Language: 1) El método para identificar información de carácter personal es `recognize_pii_entities()`. 2) El objeto de resultado contiene de forma nativa la propiedad `redacted_text`, en la cual los datos detectados han sido automáticamente sustituidos por caracteres de máscara.

#### Pregunta de Código 12: Evaluación de Fundamentación (Groundedness) en Flujos RAG
**Solución oficial de los desplegables:**
- **Cuadro 1:** `GroundednessEvaluator`
- **Cuadro 2:** `query=pregunta, context=fragmentos_recuperados, response=respuesta_modelo`

💡 **Justificación Técnica:** En `promptflow-evals`: 1) El evaluador oficial para medir fidelidad frente a fuentes y ausencia de alucinaciones es `GroundednessEvaluator`. 2) Para determinar si la respuesta es verídica respecto al contexto de la consulta, la función evaluadora requiere obligatoriamente `query`, `context` y `response`.


---

### Respuestas a las Preguntas de Respuesta Múltiple (Parte 2)

#### Pregunta 13: Aislamiento y Gobernanza de Cuotas en Microsoft Foundry (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** En Microsoft Foundry, un AI Hub puede contener múltiples AI Projects. Al crear un proyecto para cada departamento (Opción A) y desplegar instancias de modelos asignando cuotas de TPM específicas a cada implementación (Opción B), se garantiza un aislamiento estricto de consumo. El agotamiento de cuota de un proyecto afectará únicamente a ese departamento y no interferirá con los demás.

#### Pregunta 14: Manejo de Rate Limiting y Resiliencia HTTP 429 en Azure OpenAI (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** El patrón de diseño oficial ante límites de tasa (429) consiste en: 1) Leer el encabezado `Retry-After` que indica exactamente cuántos segundos esperar para que el cubo de tokens se rellene (Opción A). 2) Utilizar retroceso exponencial con jitter (Opción B) para evitar que múltiples hilos concurrentes vuelvan a bombardear la API en el mismo instante exacto.

#### Pregunta 15: Configuración de Directivas de Filtro de Contenido en Content Safety (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** 1) En Azure OpenAI / Content Safety, seleccionar el umbral 'Medium' (Opción A) bloquea automáticamente tanto el contenido clasificado como 'Medium' como el clasificado como 'High', permitiendo únicamente 'Safe' y 'Low'. 2) La protección contra ataques de elusión de instrucciones del sistema y jailbreaks se implementa activando 'Prompt Shields for user prompts' (Opción B).

#### Pregunta 16: Secuencia de Entrenamiento para Clasificación de Texto Personalizada (Selecciona TRES en orden)
**Opciones Correctas:** **A, B, C**

💡 **Justificación Técnica:** El ciclo de vida oficial en Azure AI Language Studio es: 1) Crear el proyecto de clasificación personalizado conectado a un Azure Storage con los datos crudos (Opción A). 2) Etiquetar los datos cumpliendo el requisito mínimo de la plataforma de al menos 10 ejemplos por clase (Opción B). 3) Iniciar el trabajo de entrenamiento supervisado (`Train model`) configurando la partición de validación (Opción C).

#### Pregunta 17: Búsqueda Híbrida con Azure AI Search y RRF (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** En Azure AI Search: 1) La búsqueda híbrida ejecuta de forma paralela la consulta BM25 sobre texto plano y la consulta KNN/HNSW sobre el campo vectorial en una única llamada a la API (Opción A). 2) El algoritmo RRF (Reciprocal Rank Fusion) toma las clasificaciones ordinales de ambos métodos y computa una puntuación unificada basada en la posición relativa en los rankings, resolviendo la disparidad de escalas numéricas de forma automática (Opción B).

#### Pregunta 18: Seguridad y Aislamiento de Red en Azure AI Services (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** El patrón de aislamiento de red para servicios PaaS en Azure exige: 1) Crear un Private Endpoint que asigne una IP privada de la VNet al recurso mediante Azure Private Link (Opción A). 2) Desactivar el acceso público ('Public network access: Disabled') para que cualquier intento de conexión externa a través de la IP pública del servicio sea descartado en el perímetro de Azure (Opción B).

#### Pregunta 19: Especificación Model Context Protocol (MCP) en Sistemas Agénticos (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** En la especificación oficial de MCP: 1) Se definen dos mecanismos estándar de transporte de mensajes JSON-RPC: `stdio` (ideal para procesos locales y extensiones de IDE/agentes locales) y `SSE/HTTP` (para servidores distribuidos en red) (Opción A). 2) Las `Tools` exponen capacidades ejecutables estructuradas que el LLM puede seleccionar e invocar dinámicamente con parámetros validados (Opción B).

#### Pregunta 20: Defensa en Profundidad de 4 Capas para IA Responsable (Selecciona TRES)
**Opciones Correctas:** **A, B, C**

💡 **Justificación Técnica:** Las capas 3 y 4 corresponden al desarrollador de la aplicación: el System Prompt con restricciones de comportamiento (Opción A) y los ejemplos Few-Shot para anclar la respuesta (Opción B) pertenecen a la Capa 3 (Metaprompt). El diseño de la UI con atribución de fuentes, disclaimers y botones de retroalimentación humana (Opción C) pertenece a la Capa 4 (Experiencia de usuario). D corresponde a la Capa 1 y E a la Capa 2.

#### Pregunta 21: Modelos Predefinidos y Compuestos en Document Intelligence (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** 1) Document Intelligence incluye modelos preentrenados listos para producción para documentos estándar; `prebuilt-receipt` extrae comerciantes, líneas de productos e impuestos directamente sin entrenamiento (Opción A). 2) Cuando se manejan múltiples variantes de documentos personalizados, la técnica de `Composed Models` (Opción B) unifica múltiples modelos especializados bajo un único identificador con clasificación automática.

#### Pregunta 22: Azure AI Vision y Modelos Fundacionales Florence (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** La plataforma Azure AI Vision moderna (basada en el modelo fundacional Florence) ofrece: 1) Embeddings multimodales compartidos (Opción A), donde un texto y una imagen conceptualmente afines se sitúan muy cerca en el espacio vectorial. 2) Generación de subtítulos densos (`Dense Captions`) y descripciones completas en lenguaje natural con cuadros delimitadores de los objetos relevantes (Opción B).

#### Pregunta 23: Conversational Language Understanding (CLU) - Componentes de Entidad (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** En CLU: 1) Para conjuntos cerrados de valores fijos con variantes o sinónimos (como estaciones o ciudades), el componente más determinista y rápido es una lista (`List Component`) (Opción A). 2) Para conceptos temporales universales complejos (fechas, horas, números), Azure Language proporciona componentes precompilados (`Prebuilt Component`), como `DateTime`, que resuelven expresiones relativas de forma automática (Opción B).

#### Pregunta 24: Evaluación Cuantitativa de Alucinaciones con Groundedness (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** La métrica de Groundedness (Fundamentación) penaliza severamente cualquier afirmación que no esté explícitamente soportada por el contexto suministrado: 1) Si el modelo inventa o extrapola hechos ausentes en los fragmentos (Opción A). 2) Si la búsqueda falla o recupera contexto vacío y el modelo responde recurriendo a sus memorias de preentrenamiento externo en lugar de ceñirse a las fuentes corporativas (Opción B).

#### Pregunta 25: Ajuste Fino (Fine-Tuning) en Azure OpenAI - Requisitos y Formatos (Selecciona DOS)
**Opciones Correctas:** **A, B**

💡 **Justificación Técnica:** En Azure OpenAI: 1) Los modelos de chat modernos exigen obligatoriamente archivos `.jsonl` estructurados con el array `messages` (Opción A). 2) Microsoft enfatiza que Fine-Tuning no debe utilizarse para inyectar información fáctica empresarial cambiante (para eso se usa RAG con búsqueda), sino para moldear el comportamiento, tono, estructura de salida y seguimiento de instrucciones especializadas (Opción B).
