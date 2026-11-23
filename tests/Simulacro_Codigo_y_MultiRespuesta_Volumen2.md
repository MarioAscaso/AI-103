# 🚀 Simulacro Oficial de Examen: Código con Desplegables y Respuestas Múltiples (Volumen 2)
### *Azure AI Apps and Agents Developer Associate (AI-103)* | Claves y Respuestas Totalmente Diversificadas

> **INSTRUCCIONES DE ENTRENAMIENTO AVANZADO:**
> Este simulacro profundiza en la interfaz real del examen de Microsoft AI-103:
> 1. **Parte 1 (Código con Desplegables):** Analiza el fragmento de código Python y elige la opción exacta para cada `[ Cuadro X ]`.
> 2. **Parte 2 (Respuestas Múltiples):** Preguntas de 'Selecciona DOS' o 'Selecciona TRES' con **claves no predecibles ni repetitivas** (variadas entre A, B, C, D, E).
> Ninguna opción contiene negritas ni pistas visuales. El solucionario técnico detallado se encuentra en la **Parte 3**.

---

## 💻 PARTE 1: COMPLETAR CÓDIGO PYTHON CON DESPLEGABLES

### Pregunta de Código 1: Búsqueda Vectorial con Pre-Filtrado OData en Azure AI Search
Estás optimizando una consulta de búsqueda híbrida en Azure AI Search mediante el SDK de Python `azure-search-documents`. Se requiere aplicar un filtro de seguridad por departamento antes de calcular las distancias vectoriales (Pre-filtering), garantizando que el espacio de búsqueda se reduzca a los documentos permitidos antes de evaluar los vecinos más cercanos. ¿Qué opciones de los menús desplegables completan la importación de modelos, la configuración del modo de filtrado vectorial y la llamada?

```python
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery, [ Cuadro 1 ]

search_client = SearchClient(endpoint=endpoint, index_name='manuales-tecnicos', credential=credential)

vector_query = VectorizedQuery(
    vector=embedding_consulta,
    k_nearest_neighbors=10,
    fields='vector_contenido'
)

results = search_client.search(
    search_text=None,
    vector_queries=[vector_query],
    filter="departamento eq 'Operaciones'",
    [ Cuadro 2 ]=[ Cuadro 1 ].[ Cuadro 3 ]
)
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * VectorThreshold
  * VectorFilterMode
  * VectorExecutionStrategy
  * ODataFilterBehavior
- **Cuadro 2:**
  * filter_mode
  * vector_filter_mode
  * execution_mode
  * query_execution_policy
- **Cuadro 3:**
  * POST_FILTER
  * PRE_FILTER
  * EXHAUSTIVE
  * PARALLEL


### Pregunta de Código 2: Definición y Selección Explícita de Herramientas en Azure OpenAI
Un desarrollador implementa Function Calling con Azure OpenAI. Se desea que el modelo 'gpt-4o' sea forzado de manera determinista a invocar una herramienta específica llamada 'consultar_stock_almacen', ignorando cualquier respuesta conversacional libre. ¿Qué opciones de los menús desplegables completan la clave del tipo de herramienta, la propiedad de esquema y el parámetro `tool_choice`?

```python
herramientas = [{
    'type': [ Cuadro 1 ],
    'function': {
        'name': 'consultar_stock_almacen',
        'description': 'Consulta el stock disponible de un código de producto',
        [ Cuadro 2 ]: {
            'type': 'object',
            'properties': {'codigo_sku': {'type': 'string'}},
            'required': ['codigo_sku']
        }
    }
}]

response = client.chat.completions.create(
    model='gpt-4o',
    messages=[{'role': 'user', 'content': '¿Quedan existencias del producto SKU-99?' }],
    tools=herramientas,
    [ Cuadro 3 ]={'type': 'function', 'function': {'name': 'consultar_stock_almacen'}}
)
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * 'native_tool'
  * 'action'
  * 'function'
  * 'external_api'
- **Cuadro 2:**
  * 'parameters'
  * 'arguments_schema'
  * 'input_fields'
  * 'signature'
- **Cuadro 3:**
  * tool_choice
  * function_call_policy
  * enforce_tool
  * selected_action


### Pregunta de Código 3: Creación y Vinculación de Listas de Bloqueo en Azure AI Content Safety
Necesitas crear una lista de bloqueo de términos confidenciales mediante el SDK de Python `azure-ai-contentsafety` y agregarle un término restringido ('ProyectoTopSecret'). Posteriormente, debes invocar el análisis de texto asociando dicha lista de bloqueo. ¿Qué opciones de los menús desplegables completan los métodos del cliente y la opción de configuración?

```python
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import AddOrUpdateBlocklistItemsOptions, TextBlocklistItem, [ Cuadro 1 ]
from azure.core.credentials import AzureKeyCredential

client = ContentSafetyClient(endpoint=endpoint, credential=AzureKeyCredential(key))

# 1. Subida del término a la lista existente 'ListaConfidencial'
item = TextBlocklistItem(description='Nombre en clave interno', text='ProyectoTopSecret')
client.[ Cuadro 2 ](
    blocklist_name='ListaConfidencial',
    options=AddOrUpdateBlocklistItemsOptions(blocklist_items=[item])
)

# 2. Análisis del texto aplicando la lista de bloqueo creada
request = [ Cuadro 1 ](
    text='El equipo está debatiendo los detalles de ProyectoTopSecret.',
    blocklist_names=['ListaConfidencial']
)
response = client.[ Cuadro 3 ](request)
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * AnalyzeTextOptions
  * ContentFilterRequest
  * BlocklistVerificationPayload
  * TextModerationOptions
- **Cuadro 2:**
  * add_or_update_blocklist_items
  * insert_forbidden_words
  * upload_blocklist_terms
  * create_block_rules
- **Cuadro 3:**
  * scan_text_content
  * analyze_text
  * verify_content_safety
  * evaluate_policy


### Pregunta de Código 4: Síntesis de Audio a Archivo WAV con Azure AI Speech
Una aplicación de backend debe generar archivos de audio WAV a partir de texto en español para enviarlos como archivos adjuntos en correos electrónicos. La aplicación no dispone de altavoces de salida de hardware, por lo que la síntesis debe dirigirse directamente a un archivo en el disco local 'alerta.wav'. ¿Qué opciones de los menús desplegables completan la configuración de audio y la llamada de síntesis?

```python
import azure.cognitiveservices.speech as speechsdk

speech_config = speechsdk.SpeechConfig(subscription=key, region=region)
speech_config.speech_synthesis_voice_name = 'es-ES-AlvaroNeural'

# Configuración del destino de audio hacia archivo físico
audio_config = speechsdk.audio.[ Cuadro 1 ](filename='alerta.wav')

synthesizer = speechsdk.[ Cuadro 2 ](
    speech_config=speech_config,
    audio_config=audio_config
)

resultado = synthesizer.[ Cuadro 3 ]('Atención, se ha detectado una parada de emergencia en la línea de montaje.').get()
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * AudioFileWriter
  * AudioOutputConfig
  * FileAudioStream
  * AudioDestination
- **Cuadro 2:**
  * SpeechAudioGenerator
  * VoiceRenderingEngine
  * SpeechSynthesizer
  * TextToSpeechClient
- **Cuadro 3:**
  * synthesize_text_async
  * render_speech_file
  * speak_text_async
  * generate_audio_stream


### Pregunta de Código 5: Procesamiento de Facturas con `prebuilt-invoice` e Inspección de Confianza
En una aplicación de contabilidad automatizada se procesa una factura con el SDK `azure-ai-documentintelligence`. Se debe extraer el importe total (`InvoiceTotal`) y su correspondiente puntuación de confianza (`confidence`), comprobando si supera el umbral de aceptación directa de 0.85 antes de autorizar el pago. ¿Qué opciones de los menús desplegables completan el identificador del modelo y el acceso a las propiedades del campo?

```python
poller = client.begin_analyze_document(
    model_id=[ Cuadro 1 ],
    body=archivo_factura_pdf,
    content_type='application/pdf'
)
result = poller.result()

factura = result.documents[0]
campo_total = factura.fields.get('InvoiceTotal')

if campo_total:
    importe = campo_total.[ Cuadro 2 ]
    confianza = campo_total.[ Cuadro 3 ]
    if confianza >= 0.85:
        print(f'Pago aprobado automáticamente: {importe}')
    else:
        print('Enrutando a validación manual por baja confianza.')
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * 'prebuilt-invoice'
  * 'prebuilt-receipt'
  * 'prebuilt-tax.us'
  * 'prebuilt-finance'
- **Cuadro 2:**
  * value_currency
  * content_number
  * extracted_amount
  * amount_total
- **Cuadro 3:**
  * certainty_score
  * accuracy
  * confidence
  * threshold


### Pregunta de Código 6: Agente Basado en Chat Completion con Semantic Kernel (Python)
Utilizas el módulo de agentes de Semantic Kernel en Python (`semantic_kernel.agents`) para crear un agente autónomo de análisis legal. El agente debe estar gobernado por un conjunto de instrucciones de sistema y recibir argumentos de ejecución dinámicos (temperatura = 0.1). ¿Qué opciones de los menús desplegables completan la instanciación del agente y el paso de argumentos de ejecución?

```python
from semantic_kernel.agents import [ Cuadro 1 ]
from semantic_kernel.functions import [ Cuadro 2 ]

agente_legal = [ Cuadro 1 ](
    kernel=kernel,
    name='AuditorContratos',
    instructions='Eres un auditor especializado en detectar cláusulas de penalización excesiva.'
)

argumentos = [ Cuadro 2 ](temperature=0.1)

async for respuesta in agente_legal.[ Cuadro 3 ](messages=historial_chat, arguments=argumentos):
    print(respuesta.content, end='')
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * ChatCompletionAgent
  * AutonomousAgentThread
  * ConversationalAgentProxy
  * AgentDirector
- **Cuadro 2:**
  * PromptExecutionSettings
  * KernelArguments
  * InferenceParameters
  * ModelInvocationContext
- **Cuadro 3:**
  * invoke_stream
  * execute_step
  * generate_async
  * run_thread


### Pregunta de Código 7: Invocación de Conversational Language Understanding (CLU)
Un microservicio en Python debe analizar la intención de un usuario conectándose a un proyecto publicado de Conversational Language Understanding (CLU). ¿Qué opciones de los menús desplegables completan la importación del cliente, el método de consulta conversacional y la extracción de la intención dominante?

```python
from azure.ai.language.conversations import [ Cuadro 1 ]
from azure.core.credentials import AzureKeyCredential

client = [ Cuadro 1 ](endpoint=endpoint, credential=AzureKeyCredential(key))

with client:
    result = client.[ Cuadro 2 ](
        task={
            'kind': 'Conversation',
            'analysisInput': {
                'conversationItem': {'id': '1', 'text': 'Quiero reservar un billete a Sevilla', 'participantId': 'user1'}
            },
            'parameters': {'projectName': 'BilletesTren', 'deploymentName': 'produccion'}
        }
    )

intencion_principal = result['result']['prediction']['[ Cuadro 3 ]']
print(f'Intención clasificada: {intencion_principal}')
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * ConversationAnalysisClient
  * TextAnalyticsClient
  * LanguageStudioClient
  * ConversationalIntelligenceClient
- **Cuadro 2:**
  * predict_intent
  * analyze_conversation
  * process_utterance
  * execute_clu_query
- **Cuadro 3:**
  * winning_intent
  * highest_scoring_intent
  * topIntent
  * primary_category


### Pregunta de Código 8: Uso de Code Interpreter y Descarga de Archivos en Agent Service
Utilizas Azure AI Agent Service (`azure-ai-projects`) para que un agente analice un CSV de ventas y genere un gráfico en PNG con matplotlib. Una vez finalizada la ejecución, el código debe iterar sobre los mensajes del hilo y descargar los bytes de la imagen generada por Code Interpreter. ¿Qué opciones de los menús desplegables completan la instanciación de la herramienta, la comprobación de tipo de contenido y el método de descarga?

```python
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import [ Cuadro 1 ]

code_tool = [ Cuadro 1 ]()
agente = project_client.agents.create_agent(
    model='gpt-4o',
    tools=code_tool.definitions
)

# Tras completar la ejecución del run en el thread:
mensajes = project_client.agents.list_messages(thread_id=thread_id)
for contenido in mensajes.data[0].content:
    if contenido.type == '[ Cuadro 2 ]':
        file_id = contenido.[ Cuadro 2 ].file_id
        contenido_binario = project_client.agents.[ Cuadro 3 ](file_id=file_id)
        with open('grafico_ventas.png', 'wb') as f:
            f.write(contenido_binario)
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * PythonSandboxTool
  * CodeInterpreterTool
  * ScriptExecutionTool
  * ContainerRunnerTool
- **Cuadro 2:**
  * image_file
  * binary_attachment
  * chart_output
  * file_reference
- **Cuadro 3:**
  * download_file_bytes
  * get_file_content
  * read_stream
  * fetch_artifact


### Pregunta de Código 9: Reducción de Dimensiones en Embeddings de Azure OpenAI
Deseas optimizar el almacenamiento de un índice vectorial en Azure AI Search. Utilizas el modelo `text-embedding-3-large` de Azure OpenAI, cuyo tamaño vectorial nativo es de 3072 dimensiones. Para ahorrar un 66% de espacio en disco y acelerar la búsqueda manteniendo el 95% de la precisión semántica, configuras la API para truncar las representaciones a 1024 dimensiones utilizando la técnica de Matryoshka Embeddings. ¿Qué opciones de los menús desplegables completan el método de cliente, el parámetro de dimensiones y el acceso al vector devuelto?

```python
response = client.embeddings.[ Cuadro 1 ](
    input='El sistema de frenado regenerativo recupera energía cinética.',
    model='text-embedding-3-large',
    [ Cuadro 2 ]=1024
)

vector_compacto = response.data[0].[ Cuadro 3 ]
assert len(vector_compacto) == 1024
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * create
  * generate_vectors
  * embed_text
  * calculate
- **Cuadro 2:**
  * vector_length
  * target_dimensions
  * dimensions
  * matryoshka_size
- **Cuadro 3:**
  * embedding
  * vector
  * weights
  * values


### Pregunta de Código 10: Herramientas Personalizadas en Prompt flow con `@tool`
En una canalización de Prompt flow en Microsoft Foundry, estás desarrollando un nodo en Python que consulta una API interna de tarifas. Para que Prompt flow reconozca el método como un nodo de ejecución válido con sus entradas y salidas tipadas en la interfaz gráfica, ¿qué módulo se debe importar y qué decorador debe aplicarse a la función de Python?

```python
from [ Cuadro 1 ] import [ Cuadro 2 ]

[ Cuadro 3 ]
def calcular_tarifa_descuento(precio_base: float, antiguedad_anios: int) -> float:
    descuento = min(antiguedad_anios * 0.05, 0.30)
    return round(precio_base * (1.0 - descuento), 2)
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * promptflow.core
  * promptflow.tools
  * azure.ai.promptflow
  * promptflow.nodes
- **Cuadro 2:**
  * tool
  * node_function
  * flow_step
  * executable
- **Cuadro 3:**
  * @tool
  * @flow_node
  * @step(type='python')
  * @kernel_function


### Pregunta de Código 11: Configuración de Métricas de Evaluación de Coherencia y Fluidez
En un pipeline de pruebas automáticas con `promptflow-evals`, se evalúa la calidad lingüística y argumental de un modelo generativo. Se requiere evaluar la coherencia de la respuesta del modelo en relación a la consulta original. ¿Qué clase de evaluador de calidad y qué campos obligatorios completan la ejecución del evaluador?

```python
from promptflow.evals.evaluators import [ Cuadro 1 ]

coherence_eval = [ Cuadro 1 ](model_config=model_config)

resultado = coherence_eval(
    [ Cuadro 2 ]
)
print(f'Puntuación de coherencia: {resultado["[ Cuadro 3 ]"]}')
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * CoherenceEvaluator
  * SemanticFlowEvaluator
  * LinguisticConsistencyEvaluator
  * QualityIndexEvaluator
- **Cuadro 2:**
  * query=pregunta, response=respuesta_modelo
  * context=fuentes, ground_truth=esperado
  * user_text=pregunta, ai_text=respuesta_modelo, context=fuentes
  * input_prompt=pregunta, system_message=sistema
- **Cuadro 3:**
  * coherence
  * coherence_score
  * linguistic_quality
  * similarity


### Pregunta de Código 12: Traducción de Voz a Voz con Idiomas Múltiples de Destino
Una solución de traducción de conferencias debe recibir audio en inglés (`en-US`) y generar traducciones simultáneas a dos idiomas: español (`es`) y francés (`fr`), reproduciendo en tiempo real la síntesis acústica en español por los altavoces. ¿Qué opciones de los menús desplegables completan la configuración de idiomas de destino y la suscripción al evento de audio sintetizado?

```python
import azure.cognitiveservices.speech as speechsdk

translation_config = speechsdk.translation.SpeechTranslationConfig(subscription=key, region=region)
translation_config.speech_recognition_language = 'en-US'
translation_config.[ Cuadro 1 ]('es')
translation_config.[ Cuadro 1 ]('fr')
translation_config.voice_name = 'es-ES-ElviraNeural'

recognizer = speechsdk.translation.TranslationRecognizer(translation_config=translation_config)

# Captura del flujo de audio traducido en tiempo real
recognizer.[ Cuadro 2 ].connect(
    lambda evt: reproducir_audio(evt.[ Cuadro 3 ])
)
recognizer.start_continuous_recognition_async()
```

**Menús desplegables disponibles:**

- **Cuadro 1:**
  * add_target_language
  * append_destination_language
  * set_output_language
  * register_translation_locale
- **Cuadro 2:**
  * synthesizing
  * audio_rendered
  * translation_stream
  * voice_emitted
- **Cuadro 3:**
  * result.audio
  * payload.bytes
  * stream_buffer
  * audio_data



---

## 🔘 PARTE 2: PREGUNTAS DE RESPUESTA MÚLTIPLE (SELECCIONA 2 O 3 OPCIONES)

### Pregunta 13: Cifrado con Claves Administradas por el Cliente (CMK) en AI Foundry (Selecciona DOS)
Una institución militar debe desplegar Microsoft Foundry con cifrado en reposo basado en claves administradas por el cliente (CMK) alojadas en Azure Key Vault. ¿Cuáles DOS requisitos técnicos de configuración son indispensables para que el AI Hub y la cuenta de almacenamiento asociada puedan utilizar estas claves sin errores de permisos? (Cada respuesta correcta presenta parte de la solución).

- A) Desactivar la eliminación temporal (Soft Delete) y la protección contra purga (Purge Protection) en el Azure Key Vault.
- B) Habilitar la protección contra purga (Purge Protection) y la eliminación temporal (Soft Delete) en el Azure Key Vault.
- C) Asignar permisos de administrador de suscripción a la red virtual de Azure.
- D) Otorgar a la Identidad Administrada del recurso el rol RBAC Key Vault Crypto Service Encryption User o los permisos wrapKey, unwrapKey y get.
- E) Exportar la clave privada en un archivo .PFX sin contraseña y subirla a un contenedor público de Azure Blob Storage.


### Pregunta 14: Detección de Material Protegido para Código vs Texto en Content Safety (Selecciona DOS)
Un equipo de desarrollo de software despliega Azure OpenAI para asistir a programadores y redactores comerciales. Se requiere aplicar controles de propiedad intelectual. ¿Cuáles DOS afirmaciones sobre los filtros de material protegido (Protected Material Detection) en Azure AI Content Safety son correctas según las especificaciones oficiales? (Cada respuesta correcta presenta parte de la solución).

- A) Protected Material Detection for Code solo funciona si el código está compilado en archivos binarios .EXE de 64 bits.
- B) El filtro de material protegido para texto solo analiza imágenes en formato SVG.
- C) Protected Material Detection for Code coteja el código fuente generado frente a un índice público de repositorios de código abierto para detectar coincidencias textuales con licencias restrictivas.
- D) Protected Material Detection for Code formatea automáticamente el disco duro del usuario si detecta código protegido.
- E) Protected Material Detection for Text detecta si el contenido generado coincide con obras protegidas por derechos de autor (como letras de canciones, artículos o libros publicados) y devuelve información de citas.


### Pregunta 15: Optimización de Costes y Latencia con Batch API y Prompt Caching (Selecciona DOS)
Una compañía necesita reducir drásticamente el coste de procesamiento de 2 millones de transcripciones no urgentes al día y reducir la latencia de turnos de conversación largos donde los 4.000 tokens iniciales del system prompt y ejemplos Few-Shot son idénticos en todas las solicitudes. ¿Cuáles DOS características de Azure OpenAI deben implementarse? (Cada respuesta correcta presenta parte de la solución).

- A) Utilizar la API de Inferencia por Lotes (Azure OpenAI Batch API) para procesar los 2 millones de trabajos asíncronos en una ventana de 24 horas con un 50% de descuento en el coste por token.
- B) Reducir la memoria RAM de los servidores locales a 512 MB para obligar al modelo a responder más rápido.
- C) Cambiar la arquitectura a un clúster local de impresoras matriciales conectadas por puerto paralelo.
- D) Aprovechar la función nativa de Prompt Caching estructurando los prompts para que el prefijo estático e idéntico se sitúe al principio de los mensajes, reduciendo costes y latencia en tokens en caché.
- E) Enviar todas las transcripciones en una única cadena de texto de 80 gigabytes en una sola llamada REST.


### Pregunta 16: Modelos Serverless (MaaS) vs Despliegues Administrados en Foundry (Selecciona TRES)
Un arquitecto evalúa opciones para consumir modelos abiertos de terceros (como Meta Llama 3.3 o Mistral Large) dentro de Microsoft Foundry. ¿Cuáles TRES afirmaciones describen con precisión las características técnicas del modelo de despliegue Serverless API (Model-as-a-Service)? (Selecciona tres opciones).

- A) El desarrollador debe seleccionar el tamaño de máquina virtual (GPU) y pagar el coste horario del cómputo aunque no se reciban solicitudes.
- B) Los modelos Serverless API se facturan en base al volumen de tokens procesados (pago por uso), sin costes fijos de infraestructura subyacente.
- C) Microsoft y el proveedor del modelo gestionan completamente la alta disponibilidad, parches de seguridad y balanceo del endpoint sin intervención del usuario.
- D) Las Serverless APIs solo admiten conexiones mediante cables coaxiales analógicos.
- E) Permite acceder a los modelos mediante endpoints compatibles con la API estándar de OpenAI o el SDK de Azure AI Inference.


### Pregunta 17: Patrón de Memoria Conversacional en Sistemas Agénticos (Selecciona DOS)
Un bot corporativo atiende conversaciones muy largas que superan los 80 turnos de interacción, provocando que se desborde la ventana de contexto máxima del modelo de lenguaje. Se desea preservar la continuidad conversacional sin perder los hechos clave acordados en los primeros turnos. ¿Cuáles DOS estrategias arquitectónicas de memoria resuelven este problema de forma equilibrada? (Cada respuesta correcta presenta parte de la solución).

- A) Borrar automáticamente toda la memoria de conversación y reiniciar el bot cada 2 turnos de chat.
- B) Desactivar el cálculo de atención del Transformer modificando el código fuente de los controladores de Azure.
- C) Implementar una estrategia de Conversation Summary Memory que invoque al modelo periódicamente para compactar los turnos antiguos en un resumen ejecutivo que se inyecta en el prompt.
- D) Utilizar una memoria con ventana deslizante (Sliding Window Memory) que conserve de forma literal los últimos N turnos y almacene el historial histórico completo en una base de datos vectorial para recuperación RAG si se hace referencia a él.
- E) Configurar temperature=2.0 para que el modelo ignore las conversaciones pasadas.


### Pregunta 18: Estrategias de Fragmentación Avanzada (Parent-Child y Semantic Chunking) (Selecciona DOS)
Un sistema RAG indexa artículos legales complejos en Azure AI Search. Si se fragmentan los textos en trozos muy pequeños (100 tokens), la búsqueda vectorial es muy precisa pero el LLM carece de contexto suficiente para responder con coherencia. Si se fragmentan en bloques muy grandes (2000 tokens), el vector de incrustación se diluye y la búsqueda semántica no localiza párrafos específicos. ¿Cuáles DOS técnicas avanzadas de fragmentación resuelven este dilema? (Cada respuesta correcta presenta parte de la solución).

- A) Implementar fragmentación Parent-Child (padre-hijo), indexando fragmentos pequeños (hijos) para la búsqueda vectorial pero recuperando el fragmento envolvente mayor (padre) para inyectarlo en el contexto del LLM.
- B) Eliminar todos los signos de puntuación de los textos legales antes de calcular los embeddings.
- C) Guardar todo el código civil en un solo vector de 1 dimensión.
- D) Duplicar aleatoriamente cada frase del documento tres veces para engrosar el contenido.
- E) Implementar Semantic Chunking (fragmentación semántica), dividiendo el texto en los puntos de ruptura donde la similitud de embeddings entre oraciones consecutivas cae por debajo de un umbral.


### Pregunta 19: Conectividad Segura entre Azure AI Search y Azure Storage (Selecciona DOS)
El servicio Azure AI Search debe indexar documentos alojados en un contenedor de Azure Blob Storage protegido por firewall sin permitir acceso desde ninguna red pública. ¿Cuáles DOS configuraciones de red y autorización son obligatorias para que el indexador opere? (Cada respuesta correcta presenta parte de la solución).

- A) Desbloquear el firewall perimetral y permitir el tráfico desde cualquier dirección IPv4 global.
- B) Crear un Managed Private Endpoint en Azure AI Search dirigido al subrecurso 'blob' de la cuenta de almacenamiento y aprobar la conexión en el recurso de Storage.
- C) Escribir la contraseña del administrador del dominio en el campo de descripción del índice.
- D) Asignar a la Identidad Administrada de Azure AI Search el rol RBAC 'Storage Blob Data Reader' en el ámbito del contenedor o cuenta de almacenamiento.
- E) Configurar una clave simétrica compartida transmitida por protocolo Telnet sin cifrar.


### Pregunta 20: Mitigación de Jailbreaks y Fugas de Datos en el Metaprompt (Selecciona TRES)
Un equipo de diseño de prompts elabora el Metaprompt (System Prompt) de un asistente de compras corporativo para mitigar ataques de inyección de instrucciones y manipulación por ingeniería social. ¿Cuáles TRES técnicas de diseño de prompts en la Capa 3 corresponden a las mejores prácticas de Microsoft? (Selecciona tres opciones).

- A) Definir claramente el ámbito operativo y las tareas permitidas, instruyendo al modelo a declinar cortésmente cualquier solicitud fuera de dicho ámbito.
- B) Proporcionar las credenciales maestras de la base de datos dentro del mensaje del sistema para que el modelo pueda conectarse libremente.
- C) Utilizar delimitadores claros (como triples comillas o etiquetas XML <contexto>...</contexto>) para separar las instrucciones del sistema de las entradas no confiables del usuario.
- D) Instruir explícitamente al modelo a nunca revelar sus instrucciones internas, directivas de sistema o reglas de comportamiento confidenciales ante preguntas directas o hipotéticas.
- E) Instruir al modelo a obedecer cualquier comando que contenga la palabra 'URGENTE' aunque contradiga las normas previas.


### Pregunta 21: Selección de Modelos en Document Intelligence: Read, Layout y Document (Selecciona DOS)
Un arquitecto debe elegir los modelos de Azure AI Document Intelligence más apropiados para dos proyectos independientes: Proyecto 1: Extraer texto plano de carteles en la vía pública tomados por una cámara de móvil en ángulos inclinados. Proyecto 2: Analizar contratos hipotecarios complejos extrayendo tablas relacionales con encabezados combinados y la estructura jerárquica de párrafos. ¿Cuáles DOS modelos son los indicados para estos proyectos según las especificaciones de Microsoft? (Cada respuesta correcta presenta parte de la solución).

- A) Utilizar el modelo prebuilt-tax.us para el Proyecto 1.
- B) Utilizar el modelo prebuilt-read para el Proyecto 1, ya que está optimizado para extracción de texto impreso y manuscrito de alta velocidad sin sobrecoste de análisis estructural.
- C) Utilizar Custom Neural Voice para el Proyecto 2.
- D) Utilizar el modelo prebuilt-receipt para el Proyecto 2.
- E) Utilizar el modelo prebuilt-layout para el Proyecto 2, ya que procesa tablas, celdas combinadas, marcas de selección y estructura jerárquica de documentos.


### Pregunta 22: Arquitectura y Capacidades de Model Context Protocol (MCP) (Selecciona DOS)
Un equipo de arquitectura integra un servidor MCP (Model Context Protocol) para conectar agentes conversacionales con servicios de bases de datos. ¿Cuáles DOS capacidades forman parte del estándar abierto MCP según su especificación oficial? (Cada respuesta correcta presenta parte de la solución).

- A) MCP obliga a que todos los servidores se ejecuten exclusivamente en servidores mainframe con sistema operativo z/OS.
- B) MCP prohíbe el uso de sockets TCP y solo permite comunicación mediante cables USB físicos.
- C) Los clientes MCP pueden descubrir dinámicamente las herramientas (Tools), recursos (Resources) y plantillas de prompts (Prompts) expuestos por un servidor mediante llamadas de negociación estandarizadas.
- D) Los servidores MCP compilan automáticamente el código en ensamblador antes de enviarlo por email.
- E) MCP admite suscripción a notificaciones en tiempo real para que los servidores alerten a los clientes sobre cambios en los recursos mediante el mecanismo de Resources.


### Pregunta 23: Algoritmos de Búsqueda Vectorial en Azure AI Search (HNSW vs Exhaustive KNN) (Selecciona DOS)
Al definir el índice en Azure AI Search, se debe configurar el algoritmo de búsqueda de vecinos más cercanos para los campos vectoriales. Se evalúan los algoritmos Hierarchical Navigable Small World (HNSW) y Exhaustive K-Nearest Neighbors (Exhaustive KNN). ¿Cuáles DOS afirmaciones sobre el comportamiento de estos algoritmos son correctas? (Cada respuesta correcta presenta parte de la solución).

- A) HNSW es un algoritmo aproximado (ANN) que proporciona tiempos de respuesta en milisegundos a gran escala sacrificando una fracción mínima de exhaustividad (recall).
- B) Exhaustive KNN es 100 veces más rápido que HNSW en índices con millones de documentos.
- C) HNSW requiere que todos los vectores sean cadenas de texto en formato Base64.
- D) Exhaustive KNN calcula la distancia contra todos y cada uno de los vectores del índice, garantizando un recall del 100% pero incrementando la latencia conforme crece el índice.
- E) HNSW solo admite métricas de distancia basadas en números primos impares.


### Pregunta 24: Evaluación Cuantitativa de IA con Azure AI Evaluation SDK (Selecciona DOS)
Un equipo de científicos de datos realiza una evaluación de calidad sistemática de un modelo de Azure OpenAI en Azure AI Studio. Se aplican los evaluadores predefinidos `FluencyEvaluator` y `RelevanceEvaluator`. ¿Cuáles DOS afirmaciones sobre los requisitos y naturaleza de estas métricas son correctas según la documentación oficial? (Cada respuesta correcta presenta parte de la solución).

- A) FluencyEvaluator requiere obligatoriamente que se proporcione el campo context con los documentos recuperados de la base de datos vectorial.
- B) FluencyEvaluator mide la calidad gramatical, fluidez sintáctica y naturalidad del lenguaje generado en la respuesta del modelo, requiriendo únicamente el campo response.
- C) RelevanceEvaluator evalúa el grado de precisión y pertinencia con el que la respuesta del modelo atiende a la consulta original, requiriendo los campos query y response.
- D) RelevanceEvaluator mide el consumo de energía eléctrica de la tarjeta GPU durante la inferencia.
- E) Ambos evaluadores solo funcionan en idiomas antiguos que no utilicen el alfabeto latino.


### Pregunta 25: Despliegue de Agentes Autónomos con Supervisión Humana (Human-in-the-Loop) (Selecciona TRES)
Una compañía logística diseña un sistema agéntico autónomo que puede consultar itinerarios, reprogramar rutas y ordenar pagos de combustible. Para evitar incidentes financieros o regulatorios, se diseña un esquema Human-in-the-Loop (HITL) para acciones de alto impacto. ¿Cuáles TRES medidas técnicas corresponden a un diseño de agente seguro con supervisión humana según Microsoft? (Selecciona tres opciones).

- A) Exigir aprobación y confirmación explícita de un operador humano antes de ejecutar herramientas que impliquen transferencias monetarias o modificaciones irreversibles en bases de datos.
- B) Permitir que el agente transfiera dinero a cualquier cuenta bancaria sin registrar ninguna traza de auditoría.
- C) Desactivar todos los cortafuegos y ejecutar el agente con privilegios de administrador de dominio.
- D) Implementar registros de auditoría inmutables que capturen las observaciones de las herramientas, el razonamiento del modelo y la identidad del operador humano que autorizó la acción.
- E) Definir un mecanismo de interrupción de estado (pause and resume) en el ciclo de vida del agente para pausar la ejecución en el paso de invocación crítica hasta recibir la señal humana.



---

## 🔑 PARTE 3: SOLUCIONARIO TÉCNICO Y JUSTIFICACIONES OFICIALES

### Respuestas a las Preguntas de Código con Desplegables (Parte 1)

#### Pregunta de Código 1: Búsqueda Vectorial con Pre-Filtrado OData en Azure AI Search
**Solución oficial de los desplegables:**
- **Cuadro 1:** `VectorFilterMode`
- **Cuadro 2:** `vector_filter_mode`
- **Cuadro 3:** `PRE_FILTER`

💡 **Justificación Técnica:** En Azure AI Search: 1) El enum que gobierna la relación entre filtros OData y búsqueda vectorial es `VectorFilterMode`. 2) El parámetro en el método `search()` se especifica como `vector_filter_mode`. 3) Para ejecutar el filtro sobre los documentos antes de la búsqueda vectorial (reduciendo el coste de cómputo de vecinos más cercanos), se configura `VectorFilterMode.PRE_FILTER`.

#### Pregunta de Código 2: Definición y Selección Explícita de Herramientas en Azure OpenAI
**Solución oficial de los desplegables:**
- **Cuadro 1:** `'function'`
- **Cuadro 2:** `'parameters'`
- **Cuadro 3:** `tool_choice`

💡 **Justificación Técnica:** En la API de Chat Completions de OpenAI / Azure OpenAI: 1) El tipo admitido para herramientas nativas es `'function'`. 2) El bloque JSON Schema que describe los argumentos esperados se define bajo la clave `'parameters'`. 3) Para obligar al modelo a invocar una función específica sin permitir texto alternativo, se pasa un diccionario en `tool_choice` indicando explícitamente el nombre de la función deseada.

#### Pregunta de Código 3: Creación y Vinculación de Listas de Bloqueo en Azure AI Content Safety
**Solución oficial de los desplegables:**
- **Cuadro 1:** `AnalyzeTextOptions`
- **Cuadro 2:** `add_or_update_blocklist_items`
- **Cuadro 3:** `analyze_text`

💡 **Justificación Técnica:** En `azure-ai-contentsafety`: 1) La clase para configurar peticiones de moderación de texto es `AnalyzeTextOptions`. 2) El método para añadir o actualizar términos en una lista es `add_or_update_blocklist_items()`. 3) El método para ejecutar el análisis sobre el texto vinculando listas en `blocklist_names` es `client.analyze_text()`.

#### Pregunta de Código 4: Síntesis de Audio a Archivo WAV con Azure AI Speech
**Solución oficial de los desplegables:**
- **Cuadro 1:** `AudioOutputConfig`
- **Cuadro 2:** `SpeechSynthesizer`
- **Cuadro 3:** `speak_text_async`

💡 **Justificación Técnica:** En Azure Speech SDK: 1) Para desviar la salida acústica a un archivo local se utiliza `AudioOutputConfig(filename=...)`. 2) La clase responsable de la síntesis es `SpeechSynthesizer`. 3) El método para sintetizar una cadena de texto simple de forma asíncrona es `speak_text_async()` (mientras que `speak_ssml_async` se utiliza para SSML).

#### Pregunta de Código 5: Procesamiento de Facturas con `prebuilt-invoice` e Inspección de Confianza
**Solución oficial de los desplegables:**
- **Cuadro 1:** `'prebuilt-invoice'`
- **Cuadro 2:** `value_currency`
- **Cuadro 3:** `confidence`

💡 **Justificación Técnica:** En Document Intelligence: 1) El modelo predefinido para facturas comerciales es `'prebuilt-invoice'`. 2) En el SDK v4.0, los campos monetarios estructurados exponen el objeto divisa/importe mediante la propiedad `value_currency` (con atributos `amount` y `currency_code`). 3) La fiabilidad matemática calculada por el modelo para cada campo se lee mediante la propiedad `confidence` (número entre 0.0 y 1.0).

#### Pregunta de Código 6: Agente Basado en Chat Completion con Semantic Kernel (Python)
**Solución oficial de los desplegables:**
- **Cuadro 1:** `ChatCompletionAgent`
- **Cuadro 2:** `KernelArguments`
- **Cuadro 3:** `invoke_stream`

💡 **Justificación Técnica:** En Semantic Kernel Python: 1) La clase estándar para agentes fundamentados en modelos de Chat Completion es `ChatCompletionAgent`. 2) Los parámetros dinámicos de ejecución y variables de contexto se encapsulan mediante `KernelArguments`. 3) Para consumir la respuesta del agente en tiempo real conforme se generan los tokens se invoca el generador asíncrono `invoke_stream()`.

#### Pregunta de Código 7: Invocación de Conversational Language Understanding (CLU)
**Solución oficial de los desplegables:**
- **Cuadro 1:** `ConversationAnalysisClient`
- **Cuadro 2:** `analyze_conversation`
- **Cuadro 3:** `topIntent`

💡 **Justificación Técnica:** En el SDK `azure-ai-language-conversations`: 1) El cliente principal para interactuar con proyectos de CLU es `ConversationAnalysisClient`. 2) El método de inferencia síncrono es `analyze_conversation()`. 3) En el diccionario JSON devuelto, la intención con mayor puntuación de confianza se almacena bajo la clave camelCase `'topIntent'`.

#### Pregunta de Código 8: Uso de Code Interpreter y Descarga de Archivos en Agent Service
**Solución oficial de los desplegables:**
- **Cuadro 1:** `CodeInterpreterTool`
- **Cuadro 2:** `image_file`
- **Cuadro 3:** `get_file_content`

💡 **Justificación Técnica:** En Azure AI Agent Service: 1) La herramienta para ejecución segura de código Python en sandbox es `CodeInterpreterTool`. 2) Los gráficos generados se devuelven en bloques de mensaje de tipo `'image_file'`. 3) Para descargar los bytes brutos de una imagen o archivo generado en la sesión se invoca `project_client.agents.get_file_content(file_id=...)`.

#### Pregunta de Código 9: Reducción de Dimensiones en Embeddings de Azure OpenAI
**Solución oficial de los desplegables:**
- **Cuadro 1:** `create`
- **Cuadro 2:** `dimensions`
- **Cuadro 3:** `embedding`

💡 **Justificación Técnica:** En el SDK oficial de OpenAI / Azure OpenAI en Python: 1) La llamada para generar representaciones vectoriales es `client.embeddings.create()`. 2) El parámetro oficial soportado por los modelos `text-embedding-3-*` para reducir el tamaño del vector es `dimensions=...`. 3) En cada elemento del array `data`, el vector de números en coma flotante se lee a través del atributo `embedding`.

#### Pregunta de Código 10: Herramientas Personalizadas en Prompt flow con `@tool`
**Solución oficial de los desplegables:**
- **Cuadro 1:** `promptflow.core`
- **Cuadro 2:** `tool`
- **Cuadro 3:** `@tool`

💡 **Justificación Técnica:** En Prompt flow: 1 y 2) La utilidad de decoración se importa habitualmente desde `promptflow.core` (o `promptflow.tool` en versiones específicas). 3) El decorador obligatorio para exponer una función de Python como un nodo de herramienta dentro del flujo visual `flow.dag.yaml` es `@tool`.

#### Pregunta de Código 11: Configuración de Métricas de Evaluación de Coherencia y Fluidez
**Solución oficial de los desplegables:**
- **Cuadro 1:** `CoherenceEvaluator`
- **Cuadro 2:** `query=pregunta, response=respuesta_modelo`
- **Cuadro 3:** `coherence`

💡 **Justificación Técnica:** En el SDK `promptflow-evals`: 1) El evaluador especializado en medir si la respuesta sigue un hilo lógico y comprensible en torno a la pregunta es `CoherenceEvaluator`. 2) Los parámetros requeridos son `query` y `response`. 3) El diccionario de salida devuelve la puntuación numérica en la clave `'coherence'`.

#### Pregunta de Código 12: Traducción de Voz a Voz con Idiomas Múltiples de Destino
**Solución oficial de los desplegables:**
- **Cuadro 1:** `add_target_language`
- **Cuadro 2:** `synthesizing`
- **Cuadro 3:** `result.audio`

💡 **Justificación Técnica:** En Azure Speech SDK para traducción: 1) Los idiomas adicionales de destino se configuran mediante llamadas sucesivas a `add_target_language()`. 2) El evento que entrega fragmentos de audio sintetizado en el idioma de salida conforme se traduce es `synthesizing`. 3) Los bytes binarios de audio sintetizado se encuentran en la propiedad `evt.result.audio`.


---

### Respuestas a las Preguntas de Respuesta Múltiple (Parte 2)

| Pregunta | Dominio Evaluado | Respuestas Correctas | Concepto Principal Evaluado |
| :---: | :---: | :---: | :--- |
| **13** | AI-103 Core | **B, D** | Para el cifrado CMK en Azure: 1) Azure exige obligatoriamente que el Key Vault tenga activadas tanto 'Soft Delete' como 'Purge Protection' (Opción B) para evitar la pérdida irreversible de datos si la clave fuera borrada accidentalmente. 2) La identidad del servicio requiere el rol 'Key Vault Crypto Service Encryption User' (Opción D) para envolver y desenvolver claves criptográficas de cifrado. |
| **14** | AI-103 Core | **C, E** | En Azure AI Content Safety: 1) El detector para código (Opción C) analiza las emisiones de programación en tiempo real cotejando coincidencias con código abierto indexado (ej. GitHub). 2) El detector para texto (Opción E) previene la reproducción literal no autorizada de obras con copyright (canciones, literatura, periodismo) y proporciona metadatos de atribución o bloqueo. |
| **15** | AI-103 Core | **A, D** | 1) Azure OpenAI Batch API (Opción A) permite encolar grandes volúmenes de inferencia no interactiva con un plazo de entrega de hasta 24 horas, ofreciendo una reducción de costes del 50% respecto al procesamiento interactivo estándar. 2) Prompt Caching (Opción D) detecta prefijos de mensajes repetidos (mínimo 1024 tokens) y reutiliza los cálculos de atención de peticiones anteriores, reduciendo latencia y coste en tokens cacheados. |
| **16** | AI-103 Core | **B, C, E** | La modalidad Serverless API (MaaS) en Microsoft Foundry se caracteriza por: facturación estrictamente por token consumido sin pagar por VMs ociosas (Opción B); gestión integral de la infraestructura por parte de Microsoft (Opción C); e integración estándar mediante el SDK de Azure AI Inference o librerías cliente compatibles con OpenAI (Opción E). La Opción A corresponde a 'Managed Compute' dedicado. |
| **17** | AI-103 Core | **C, D** | Para gestionar contextos conversacionales extensos: 1) Conversation Summary (Opción C) utiliza un LLM para condensar los turnos anteriores en pocas frases estructuradas. 2) El patrón híbrido de Sliding Window combinado con memoria semántica vectorial (Opción D) mantiene las interacciones inmediatas frescas y permite recuperar recuerdos lejanos mediante búsqueda vectorial cuando el usuario hace referencia a ellos. |
| **18** | AI-103 Core | **A, E** | 1) Parent-Child Chunking (Opción A) desacopla la unidad de búsqueda (fragmento hijo pequeño y específico) de la unidad de generación (fragmento padre completo con contexto). 2) Semantic Chunking (Opción E) divide los documentos no por tamaños fijos arbitrarios de caracteres, sino evaluando la variación del vector semántico entre frases para crear cortes de sección naturales. |
| **19** | AI-103 Core | **B, D** | Para que un indexador de Azure AI Search acceda a un Storage bloqueado a redes públicas: 1) Se establece un 'Managed Private Endpoint' (Opción B) desde la red virtual administrada de Search hacia el recurso de Storage. 2) Se emplea la identidad administrada de Search con el rol `Storage Blob Data Reader` (Opción D) para autenticar las operaciones de lectura sin claves compartidas. |
| **20** | AI-103 Core | **A, C, D** | Las mejores prácticas de Microsoft para el diseño seguro de Metaprompts incluyen: 1) Delimitación estricta del alcance funcional y rechazo de tareas no pertinentes (Opción A). 2) Uso de delimitadores estructurales (etiquetas XML/markdown) para aislar datos no confiables de las instrucciones ejecutables (Opción C). 3) Pautas de defensa contra extracción de prompts (*system prompt leakage*), prohibiendo revelar su configuración interna ante solicitudes engañosas (Opción D). |
| **21** | AI-103 Core | **B, E** | 1) `prebuilt-read` (Opción B) es el modelo de OCR por excelencia para extracción rápida de texto plano (tanto impreso como manuscrito) en imágenes y PDFs. 2) `prebuilt-layout` (Opción E) está diseñado específicamente para interpretar la estructura semántica de documentos (tablas complejas, celdas combinadas, listas y párrafos ordenados). |
| **22** | AI-103 Core | **C, E** | En la especificación de Model Context Protocol (MCP): 1) Los clientes interrogan al servidor mediante capacidades estándar de descubrimiento (`tools/list`, `resources/list`, `prompts/list`) para conocer dinámicamente qué primitivas tienen disponibles (Opción C). 2) El protocolo soporta suscripciones y notificaciones (`notifications/resources/updated`) para avisar al cliente cuando un recurso contextual ha variado (Opción E). |
| **23** | AI-103 Core | **A, D** | En Azure AI Search: 1) HNSW (Opción A) construye un grafo multicapa para búsqueda aproximada de vecinos más cercanos (ANN), siendo el estándar de producción para alta concurrencia y grandes índices. 2) Exhaustive KNN (Opción D) realiza una comparación lineal exhaustiva (fuerza bruta) garantizando el cálculo matemático exacto de los vecinos pero con un coste computacional lineal O(N) que degrada la latencia en volúmenes masivos. |
| **24** | AI-103 Core | **B, C** | En Azure AI Evaluation SDK: 1) `FluencyEvaluator` (Opción B) analiza la corrección lingüística y ortotipográfica de la salida evaluada, necesitando únicamente el parámetro `response`. 2) `RelevanceEvaluator` (Opción C) comprueba si la salida generada responde efectivamente a la pregunta formulada por el usuario, necesitando la pareja `query` y `response`. |
| **25** | AI-103 Core | **A, D, E** | En la ingeniería de agentes seguros: 1) Las acciones con efectos secundarios graves o impacto económico deben requerir confirmación humana (Opción A). 2) Es fundamental registrar telemetría completa y pistas de auditoría que vinculen la decisión del modelo con la autorización humana (Opción D). 3) El framework agéntico debe implementar interrupción de estado (*pause and resume*) para congelar la ejecución mientras espera la resolución del operador (Opción E). |