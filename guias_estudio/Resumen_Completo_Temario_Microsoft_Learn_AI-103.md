# Resumen Integral y Exhaustivo: Curso Oficial Microsoft Learn AI-103
**Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103)**  
*Guía de Referencia Completa: 100% de los Conceptos, Arquitecturas, SDKs y Seguridad Evaluados en el Examen*

---

## 🧭 Introducción y Mapa de Competencias Oficiales

El examen **AI-103** valida la competencia técnica de un desarrollador e ingeniero de IA para diseñar, implementar, gobernar y asegurar soluciones inteligentes en la nube de Microsoft Azure utilizando **Microsoft Foundry** y **Python**.

El temario oficial se estructura en cinco dominios evaluables:
1. **Planificar y gestionar soluciones de Azure AI (25–30%)**
2. **Implementar soluciones de IA generativa con Microsoft Foundry (30–35%)**
3. **Implementar agentes con Azure AI Agent Service y Semantic Kernel (15–20%)**
4. **Implementar soluciones de procesamiento de lenguaje natural y voz (10–15%)**
5. **Implementar soluciones de visión, minería de conocimiento y extracción de información (10–15%)**

Este documento sintetiza la totalidad de los conceptos teóricos, reglas arquitectónicas, parámetros exactos de SDK y consideraciones de seguridad enseñadas en la ruta de aprendizaje oficial.

---

# MÓDULO 1: Planificar y Gestionar Soluciones de Azure AI

### 1.1 Arquitectura de Microsoft Foundry: AI Hubs y AI Projects
- **AI Hub (Recurso primario de nivel superior)**:
  - Actúa como el contenedor paraguas de gobernanza, seguridad, cómputo y conexiones compartidas a nivel de organización o departamento.
  - Vincula cuatro recursos de infraestructura dependientes:
    1. **Azure Storage Account**: Almacena datasets, artefactos de entrenamiento, código y logs.
    2. **Azure Key Vault**: Custodia secretos de conexión, credenciales y claves de cifrado (CMK).
    3. **Azure Container Registry (ACR)**: Hospeda imágenes de contenedores para entornos de ejecución personalizados.
    4. **Azure Application Insights**: Recopila telemetría distribuida, métricas de latencia y trazas de ejecución.
  - Administra las **Conexiones compartidas** (hacia Azure OpenAI, Azure AI Search, Cosmos DB) con autenticación basada en identidades administradas o claves.
- **AI Project (Espacio de trabajo subordinado)**:
  - Es el espacio de trabajo ágil donde los equipos de desarrollo crean despliegues, experimentan con prompts, evalúan modelos y orquestan agentes.
  - Hereda automáticamente las políticas de red, seguridad y conexiones del AI Hub padre, pero permite aislamiento de cuotas y control de acceso granular por proyecto.

### 1.2 Redes, Aislamiento Perimetral y Zero Trust
- **Redes Virtuales Administradas (Managed VNet)**:
  - Creadas y gestionadas automáticamente por Azure para aislar los cómputos de Foundry y los endpoints de inferencia.
  - Modos de aislamiento saliente (`isolationMode`):
    - `Disabled`: Tráfico saliente abierto a internet sin restricciones.
    - `AllowInternetOutbound`: Salida general a internet permitida para paquetes salientes.
    - **`AllowOnlyApprovedOutbound` (Modo Estricto Zero Trust)**: Bloquea todo tráfico saliente a internet. Solo permite destinos explícitamente declarados en las reglas de salida mediante:
      1. **Managed Private Endpoints**: Para conectar recursos PaaS de Azure (Azure OpenAI, Azure Key Vault, Azure AI Search, Blob Storage). Requieren aprobación de conexión privada en el recurso destino.
      2. **FQDN Outbound Rules**: Para nombres de dominio completos públicos aprobados (ej. `pypi.org` para instalación de paquetes o endpoints REST externos).
- **Zonas DNS Privadas Oficiales (Private DNS Zones)**:
  - Azure AI Services: `privatelink.cognitiveservices.azure.com`
  - Azure OpenAI dedicado: `privatelink.openai.azure.com`
  - Azure AI Search: `privatelink.search.windows.net`
  - Azure Key Vault: `privatelink.vaultcore.azure.net`
  - Azure Storage (Blob): `privatelink.blob.core.windows.net`

### 1.3 Cifrado y Claves Administradas por el Cliente (CMK)
- Por defecto, todos los datos en reposo se cifran con claves administradas por Microsoft (MMK).
- Para cumplimiento estricto con **Customer-Managed Keys (CMK)** en Azure Key Vault:
  - El Key Vault debe tener activadas dos propiedades de forma obligatoria:
    - **Soft Delete** (eliminación temporal con retención mínima de 90 días).
    - **Purge Protection** (impide la purga definitiva de la clave durante el periodo de retención).
  - Si el Key Vault usa el modelo Azure RBAC, el AI Hub debe contar con el rol de mínimo privilegio: **`Key Vault Crypto Service Encryption User`**.

### 1.4 Control de Acceso Basado en Roles (Azure RBAC)
- **Roles en Microsoft Foundry**:
  - `Azure AI Developer`: Permite crear proyectos, desplegar modelos, ejecutar experimentos y gestionar agentes. No permite modificar redes ni configuraciones de seguridad del Hub.
  - `Cognitive Services OpenAI User`: Permite realizar inferencia y enviar prompts a despliegues de Azure OpenAI.
  - `Cognitive Services OpenAI Contributor`: Permite crear, modificar y eliminar despliegues de modelos y ejecutar trabajos de Fine-Tuning.
  - `Azure ML Data Scientist`: Permite gestionar cómputos, experimentos y datasets en el plano de datos.
  - `Search Index Data Contributor`: Permite leer, escribir y actualizar documentos en índices de Azure AI Search.
  - `Search Index Data Reader`: Permite únicamente ejecutar consultas de búsqueda sobre los índices.

### 1.5 Monitorización, Costes y Throttling (HTTP 429)
- **Gestión de Cuotas**: Las cuotas de inferencia se miden en **TPM** (Tokens Por Minuto) y **RPM** (Peticiones Por Minuto).
- **Diagnóstico del error HTTP 429 (Too Many Requests)**:
  - Cabecera `x-ratelimit-remaining-tokens`: Tokens restantes en la ventana actual.
  - Cabecera `x-ratelimit-remaining-requests`: Peticiones restantes.
  - Cabecera `Retry-After`: Segundos obligatorios de espera antes del reintento.
  - **Patrón de resiliencia**: Retroceso exponencial (Exponential Backoff) combinado con variación aleatoria (*Jitter*) para mitigar colisiones.
- **Auditoría con Diagnostic Settings**:
  - Enviar la categoría de registros `RequestResponse` a Log Analytics para auditar prompts completos, respuestas, latencias y códigos de estado.

---

# MÓDULO 2: Implementar Soluciones de IA Generativa con Microsoft Foundry

### 2.1 Opciones de Despliegue de Modelos
1. **Standard (Pay-as-you-go)**: Pago por cada 1.000 tokens procesados. Adecuado para desarrollo, pruebas y cargas de trabajo con tráfico bajo o esporádico.
2. **Provisioned Throughput Units (PTU)**: Reserva fija de capacidad de procesamiento dedicada.
   - Garantiza latencias ultrabajas y predecibles con SLA de disponibilidad sin variabilidad por otros inquilinos (*no noisy-neighbors*).
   - **PTU Spillover**: Mecanismo dinámico que desvía automáticamente el exceso de tráfico imprevisto hacia despliegues Standard cuando se rebasa la capacidad contratada.
3. **Model-as-a-Service (MaaS)**: Despliegue de modelos de catálogo de terceros y open source (Meta Llama 3.3, Mistral, DeepSeek, Cohere) expuestos como API serverless facturada por consumo de tokens sin gestionar GPUs subyacentes.

### 2.2 Inferencia y SDKs Oficiales
- **SDK `azure-ai-inference`**:
  ```python
  from azure.ai.inference import ChatCompletionsClient
  from azure.ai.inference.models import SystemMessage, UserMessage
  from azure.core.credentials import AzureKeyCredential

  client = ChatCompletionsClient(
      endpoint="https://mi-modelo.services.ai.azure.com/models",
      credential=AzureKeyCredential("API_KEY")
  )
  response = client.complete(
      messages=[
          SystemMessage(content="Eres un tutor de Azure."),
          UserMessage(content="Explica qué es PTU.")
      ]
  )
  ```
- **SDK `openai` con Autenticación Entra ID sin claves**:
  ```python
  from azure.identity import DefaultAzureCredential, get_bearer_token_provider
  from openai import AzureOpenAI

  token_provider = get_bearer_token_provider(
      DefaultAzureCredential(),
      "https://cognitiveservices.azure.com/.default"
  )
  client = AzureOpenAI(
      azure_endpoint="https://mi-openai.openai.azure.com/",
      azure_ad_token_provider=token_provider,
      api_version="2024-10-21"
  )
  ```

### 2.3 Hiperparámetros de Inferencia
- **`temperature` (0.0 a 2.0)**: Controla la aleatoriedad. 0.0 genera respuestas deterministas (greedy search) idóneas para extracción de datos o código; valores altos (>1.0) fomentan creatividad y diversidad.
- **`top_p` (Nucleus Sampling)**: Alternativa a la temperatura. Evalúa solo los tokens cuya probabilidad acumulada alcanza el umbral. *Recomendación oficial*: Modificar `temperature` o `top_p`, pero no ambos simultáneamente.
- **`presence_penalty` (-2.0 a 2.0)**: Penaliza la aparición de nuevos tokens en función de si ya han aparecido al menos una vez en el texto (fomenta introducir nuevos temas).
- **`frequency_penalty` (-2.0 a 2.0)**: Penaliza los tokens en proporción directa a cuántas veces se han repetido (previene bucles y frases idénticas).
- **`response_format={'type': 'json_schema', 'json_schema': {'strict': True, 'schema': ...}}`**: Salidas estructuradas (Structured Outputs) que garantizan al 100% el cumplimiento de esquemas JSON.

### 2.4 Azure AI Content Safety y Prompt Shields
- **Categorías de daño**: Odio (*Hate*), Violencia (*Violence*), Sexual y Autolesión (*Self-Harm*), graduadas en niveles de severidad de 0 a 7 (bloqueo por umbral bajo, medio o alto).
- **Text Blocklists**: Listas de términos o patrones prohibidos definidos por la empresa con coincidencia exacta o por subcadena que fuerzan el bloqueo determinista.
- **Prompt Shields**:
  - **User Prompt Shield**: Detecta ataques deliberados de inyección directa de prompt (*Jailbreaks*) formulados por el usuario para ignorar las directivas del sistema.
  - **Document Shield (Indirect Prompt Injection)**: Escanea texto no fiable proveniente de fuentes de terceros (PDFs, páginas web, correos) para detectar instrucciones maliciosas ocultas antes de inyectarlas en el contexto.

### 2.5 Arquitectura RAG (Retrieval-Augmented Generation) y Evaluación
- **Azure OpenAI On Your Data**: Extensión `extra_body` con `data_sources` de tipo `'azure_search'` conectando directamente el modelo al índice con autenticación por Managed Identity.
- **Evaluación formal con `azure-ai-evaluation`**:
  - `GroundednessEvaluator`: Mide si la respuesta generada se deriva estrictamente del contexto recuperado (evalúa ausencia de alucinaciones).
  - `RelevanceEvaluator`: Mide la pertinencia y resolución de la consulta formulada por el usuario.
  - `CoherenceEvaluator`: Evalúa la fluidez, coherencia y corrección sintáctica del texto.
  - `SimilarityEvaluator`: Compara la respuesta frente a una respuesta de referencia dorada (*ground truth*).

---

# MÓDULO 3: Implementar Agentes con Azure AI Agent Service y Semantic Kernel

### 3.1 Azure AI Agent Service (`azure-ai-projects`)
- Servicio totalmente gestionado para crear agentes autónomos con memoria persistente y acceso a herramientas.
- **Entidades nucleares**:
  - **Agent**: La definición de la entidad inteligente (asigna el modelo LLM, instrucciones del sistema y catálogo de herramientas).
  - **Thread**: Hilo conversacional que almacena el historial persistente de mensajes entre usuario y agente.
  - **Run**: La ejecución activa del agente sobre un hilo.
    - Estados del Run: `queued` $ightarrow$ `in_progress` $ightarrow$ `requires_action` (llamada a función externa) $ightarrow$ `completed` / `failed` / `cancelled`.
  - **Tools integradas**:
    1. `CodeInterpreterTool`: Entorno seguro y aislado (sandbox) para escribir y ejecutar código Python dinámico y procesar gráficos/datos.
    2. `AzureAISearchTool` / File Search: Recuperación semántica de documentos anexados.
    3. Funciones personalizadas (*Custom Function Calling*): Invocación de APIs externas en el cliente mediante `submit_tool_outputs_and_poll()`.
- **Model Context Protocol (MCP)**:
  - Estándar abierto que desacopla la comunicación cliente-servidor entre agentes y fuentes de datos mediante JSON-RPC sobre transporte stdio o SSE (Server-Sent Events).

### 3.2 Semantic Kernel v1.x en Python
- Framework de orquestación de código abierto de Microsoft para integrar LLMs con código nativo.
- **Componentes clave**:
  ```python
  from semantic_kernel import Kernel
  from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
  from semantic_kernel.functions import kernel_function, KernelArguments
  from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior
  from semantic_kernel.connectors.ai.open_ai import AzureChatPromptExecutionSettings

  kernel = Kernel()
  kernel.add_service(AzureChatCompletion(service_id="chat", deployment_name="gpt-4o", endpoint=ep, api_key=key))

  class MiPlugin:
      @kernel_function(name="consultar_saldo", description="Obtiene el saldo de una cuenta")
      def saldo(self, cuenta_id: str) -> str:
          return f"Saldo de {cuenta_id}: 1.250 EUR"

  kernel.add_plugin(plugin=MiPlugin(), plugin_name="BancaPlugin")

  settings = AzureChatPromptExecutionSettings(
      function_choice_behavior=FunctionChoiceBehavior.Auto(filters={"included_plugins": ["BancaPlugin"]}),
      max_auto_invoke_attempts=5
  )
  ```
- **Filtros de ejecución (Filters)**:
  - `FunctionInvocationFilter`: Intercepta llamadas a funciones nativas antes y después de su ejecución (`await next(context)`).
  - `PromptRenderFilter`: Intercepta el prompt antes de ser enviado al conector del LLM para auditar o anonimizar PII.
  - `AutoFunctionInvocationFilter`: Controla el bucle de invocación automática de herramientas.
- **Multi-Agent Orchestration (`AgentGroupChat`)**:
  - `SelectionStrategy`: Regla que determina qué agente habla a continuación (ej. `KernelFunctionSelectionStrategy`).
  - `TerminationStrategy`: Evalúa el contenido conversacional para finalizar el diálogo cuando se cumple una condición.
- **Streaming**:
  - Invocación con generador asíncrono mediante `await for chunk in kernel.invoke_stream(...)` leyendo `chunk.content`.

---

# MÓDULO 4: Procesamiento de Lenguaje Natural y Soluciones de Voz

### 4.1 Azure AI Speech (`azure.cognitiveservices.speech`)
- **Speech-to-Text (STT)**:
  - *Reconocimiento puntual*: `recognizer.recognize_once_async().get()`.
  - *Reconocimiento continuo*: Suscripción al evento `recognizer.recognized.connect(callback)` e inicio con `recognizer.start_continuous_recognition_async()`.
  - *PhraseListGrammar*: Mecanismo dinámico en memoria para aplicar sesgo léxico (*word boosting*) sobre términos médicos, marcas o tecnicismos poco frecuentes sin reentrenar modelos acústicos.
- **Text-to-Speech (TTS) y SSML**:
  - Uso de voces neuronales (*Neural Voices*) de alta calidad expresiva.
  - Etiquetas SSML estándar:
    - `<break time="2000ms" />` o `<break time="2s" />`: Inserción de silencios estructurados.
    - `<prosody pitch="+5%" rate="0.9" volume="loud">`: Control fino de tono, velocidad y volumen.
    - `<phoneme alphabet="ipa" ph="təˈmeɪtoʊ">`: Pronunciación fonética precisa para extranjerismos.
- **Traducción de Voz en Tiempo Real**:
  - `TranslationRecognizer` con `SpeechTranslationConfig`.
  - Método `add_target_language("de")` para traducir a múltiples idiomas simultáneamente en una única pasada de streaming de audio.

### 4.2 Azure AI Language (`azure.ai.textanalytics` y `conversations`)
- **Análisis de Texto y PII**:
  - `RecognizePiiEntitiesAction`: Detecta y enmascara identificadores personales (números de pasaporte, DNI, tarjetas de crédito, direcciones).
  - `ExtractSummaryAction` / `AbstractSummaryAction`: Genera resúmenes extractivos (oraciones clave textuales) o abstractivos (texto nuevo sintetizado).
  - `ConversationalSummarization`: Resumen optimizado específicamente para transcripciones con múltiples interlocutores en centros de atención telefónica (*Call Centers*).
- **Conversational Language Understanding (CLU)**:
  - Clasificación determinista de intenciones (*Intents*) y extracción de entidades (*Entities*) sobre enunciados (*Utterances*) predefinidos.
  - Ofrece latencias ultrabajas (<50ms) y coste mínimo en comparación con modelos fundacionales, ideal para enrutamiento transaccional de comandos de voz o chat en dominios cerrados.

---

# MÓDULO 5: Visión, Minería de Conocimiento y Extracción de Información

### 5.1 Azure AI Vision 4.0 (Florence)
- **Modelos fundacionales multimodales**:
  - API de Embeddings Multimodales (vectores densos de 1024 dimensiones) donde texto e imágenes se proyectan en el mismo espacio vectorial, permitiendo búsqueda semántica texto-a-imagen e imagen-a-imagen.
  - OCR con Read API (detección de texto impreso y manuscrito con orientación espacial).
  - Dense Captioning (subtitulado descriptivo detallado de regiones con coordenadas de bounding boxes).

### 5.2 Azure Content Understanding (`azure.ai.contentunderstanding`)
- Plataforma multimodal unificada que reemplaza la orquestación fragmentada de múltiples servicios.
- Permite definir un **Custom Schema** declarativo con campos tipados (`string`, `number`, `boolean`, `array`, `object`) y salida en formato Markdown estructurado.
- Ingesta en un único analizador:
  - Documentos estructurados y PDFs (`scenario='document'`).
  - Imágenes estáticas (`scenario='image'`).
  - Archivos de audio y transcripciones (`scenario='audio'`).
  - Vídeos con detección temporal (`scenario='video'`).

### 5.3 Azure AI Document Intelligence (`azure.ai.documentintelligence`)
- **Modelos preconstruidos (Prebuilt)**:
  - `prebuilt-read`: OCR de texto plano de alto rendimiento.
  - `prebuilt-layout`: Extracción de texto, tablas complejas (`tables` con filas, columnas y celdas combinadas), marcas de selección (*selection marks* como checkboxes) y encabezados.
  - `prebuilt-invoice` / `prebuilt-receipt` / `prebuilt-idDocument` / `prebuilt-tax.us.w2`: Extracción especializada de pares clave/valor documentales.
- **Modelos personalizados**:
  - *Custom Document Classifier*: Clasifica automáticamente documentos escaneados según su tipología.
  - *Custom Extraction Model* / *Composed Model*: Agrupa hasta 100 modelos específicos bajo un identificador único para extraer datos según la tipología detectada.
- **Sintaxis canónica de llamada**:
  `client.begin_analyze_document(model_id="prebuilt-layout", analyze_request=AnalyzeDocumentRequest(bytes_source=...))` $ightarrow$ `poller.result()`.

### 5.4 Azure AI Search: Búsqueda Vectorial, Híbrida y Semántica
- **Esquema de campos y atributos**:
  - `searchable`: Texto indexado tokenizado para búsqueda léxica completa.
  - `filterable`: Habilitado para predicados y filtros OData `$filter`.
  - `sortable`: Habilitado para ordenación `$orderby`.
  - `facetable`: Habilitado para navegación facetada y contadores.
  - `retrievable`: Determina si el campo se devuelve en el cuerpo de la respuesta.
- **Búsqueda Vectorial**:
  - `HNSW` (Hierarchical Navigable Small World): Grafo aproximado (ANN) de alta velocidad para millones de vectores con baja latencia. Parámetros: `m` (enlaces por nodo), `ef_construction` y `ef_search`.
  - `ExhaustiveKnn`: Búsqueda exacta por fuerza bruta que garantiza el 100% de exhaustividad (recall) para conjuntos reducidos (<100.000 documentos).
  - Métricas de distancia: `Cosine`, `DotProduct` (requiere vectores normalizados a longitud 1) y `Euclidean`.
- **Búsqueda Híbrida con RRF**:
  - Combina los resultados de la búsqueda de texto completo (BM25) con la búsqueda vectorial de embeddings utilizando **Reciprocal Rank Fusion (RRF)** para fusionar los rankings.
- **Re-ranking Semántico (Semantic Ranker L2)**:
  - Re-clasifica los resultados devueltos por RRF utilizando un modelo de lenguaje profundo de Microsoft para optimizar la relevancia contextual antes de alimentar al LLM en RAG (`query_type=QueryType.SEMANTIC`).
- **Security Trimming**:
  - Filtrado por permisos de usuario/grupo: campo `Collection(Edm.String)` filtrable.
  - **`vectorFilterMode='preFilter'`**: Aplica el filtro OData *antes* de la búsqueda vectorial en el grafo HNSW, garantizando que todos los elementos evaluados pertenezcan al usuario y evitando degradación de recall.

---

# 📊 Tabla Maestra de Decisiones Rápidas para el Examen

| Si el escenario del examen plantea... | La tecnología / configuración exacta es... | Justificación técnica oficial |
| :--- | :--- | :--- |
| **Cifrar datos en reposo con CMK y RBAC** | `Soft Delete` + `Purge Protection` + rol `Key Vault Crypto Service Encryption User` | Requisitos obligatorios de Key Vault para delegación criptográfica segura. |
| **Aislar tráfico saliente de Foundry** | Managed VNet en modo `AllowOnlyApprovedOutbound` + `Managed Private Endpoints` | Bloquea salida pública y canaliza tráfico a recursos PaaS por túneles privados. |
| **Detectar límite en HTTP 429** | Inspeccionar cabeceras `x-ratelimit-remaining-*` y aplicar `Exponential Backoff con Jitter` | Diferencia entre saturación de TPM y RPM y evita colisiones masivas de reintento. |
| **Procesamiento de LLM sin variabilidad** | `Provisioned Throughput Units (PTU)` con `PTU Spillover` | Capacidad dedicada sin noisy-neighbors y desvío a Pay-as-you-go en picos. |
| **Salida estructurada 100% válida en LLM** | `response_format={'type': 'json_schema', 'json_schema': {'strict': True, ...}}` | Structured Outputs constriñe la decodificación de tokens gramaticalmente. |
| **Mitigar Jailbreaks en usuario** | `User Prompt Shield` en Azure AI Content Safety | Escudo que analiza patrones adversarios directos contra el System Message. |
| **Mitigar inyecciones en documentos PDF** | `Document Shield` (Indirect Prompt Injection) | Analiza contenido no fiable de terceros antes de incorporarlo al contexto del LLM. |
| **Evaluar alucinaciones en RAG** | `GroundednessEvaluator` (`azure-ai-evaluation`) | Mide si la respuesta se sustenta exclusivamente en el contexto recuperado. |
| **Desacoplar herramientas de agentes** | `Model Context Protocol (MCP)` | Estándar abierto basado en JSON-RPC sobre stdio/SSE para interoperabilidad. |
| **Interceptar llamadas a plugins en SK** | `FunctionInvocationFilter` (`await next(context)`) | Middleware transversal que audita o muta argumentos antes de ejecutar la función. |
| **Prevenir bucles infinitos en SK** | `max_auto_invoke_attempts` en `AzureChatPromptExecutionSettings` | Limita las rondas sucesivas de auto-invocación de herramientas por turno. |
| **Mejorar términos raros en Speech** | `PhraseListGrammar.from_recognizer(recognizer).addPhrase(...)` | Sesgo léxico en memoria (*word boosting*) en tiempo real sin entrenar modelos. |
| **Traducción de voz simultánea en vivo** | `TranslationRecognizer` con `SpeechTranslationConfig` | Transcribe y traduce a múltiples idiomas de destino en un único pipeline. |
| **Extraer tablas y casillas de PDFs** | `DocumentIntelligenceClient.begin_analyze_document(model_id='prebuilt-layout')` | Modelo especializado que extrae geometría de tablas y selection marks. |
| **Búsqueda vectorial exacta al 100%** | Algoritmo `ExhaustiveKnn` en Azure AI Search | Búsqueda por fuerza bruta sin aproximaciones estadísticas en grafos. |
| **Filtro de seguridad en búsqueda vectorial** | `vectorFilterMode='preFilter'` | Evalúa el filtro OData antes de la búsqueda vectorial para no vaciar el top-K. |
