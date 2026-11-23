# 🎯 Banco Oficial de Preguntas de Examen (Volumen 3): Certificación Microsoft AI-103
*Azure AI Apps and Agents Developer Associate*

> [!NOTE]
> **Instrucciones para el candidato:**
> - Todas las opciones de respuesta (A, B, C, D) tienen exactamente el mismo estilo de texto plano, sin negritas ni pistas internas, garantizando una práctica objetiva y real.
> - Las respuestas correctas están distribuidas de forma equilibrada entre las 4 opciones.
> - Las soluciones justificadas se encuentran en la **Parte 2: Solucionario Técnico y Justificaciones Detalladas**.

```
Distribución de Preguntas por Dominio:
├── Dominio 1: Planificar y gestionar soluciones Azure AI (Preguntas 1 a 12) ── [25–30%]
├── Dominio 2: Implementar IA Generativa y soluciones con Agentes (Preguntas 13 a 27) ── [30–35%]
├── Dominio 3: Implementar IA Responsable y Content Safety (Preguntas 28 a 34) ── [15–20%]
├── Dominio 4: Implementar soluciones de análisis de texto y voz (Preguntas 35 a 42) ── [10–15%]
└── Dominio 5: Implementar soluciones de visión y extracción de documentos (Preguntas 43 a 50) ── [10–15%]
```

---

## 📝 PARTE 1: CUADERNILLO DE PREGUNTAS

### Dominio 1: Planificar y gestionar soluciones Azure AI

#### Pregunta 1
Una corporación utiliza Microsoft Foundry con múltiples proyectos dependientes de un único AI Hub. El equipo financiero detecta que un proyecto de investigación ha consumido el 90% de la cuota regional de TPM de GPT-4o, provocando errores HTTP 429 en las aplicaciones de atención al cliente de producción del mismo Hub. ¿Cómo debe el arquitecto de Azure restringir el consumo por proyecto para aislar cargas críticas?

- A) Crear cuotas asignadas explícitamente a cada implementación dentro de los proyectos individuales en lugar de compartir una cuota dinámica no regulada a nivel de suscripción.
- B) Deshabilitar el protocolo TCP en el proyecto de investigación durante los días laborables.
- C) Obligar a todos los desarrolladores de investigación a utilizar únicamente conexiones SSH sin interfaz gráfica.
- D) Configurar una alarma sonora en el portal de Azure que envíe un SMS al director financiero cada vez que se superen 1.000 tokens.

---

#### Pregunta 2
Deseas desplegar un modelo de código abierto (Meta Llama 3.1 70B) desde el Catálogo de Modelos de Microsoft Foundry. Necesitas que la infraestructura no requiera administración de clústeres de máquinas virtuales ni gestión de parches de sistema operativo, y que la facturación se base estrictamente en tokens consumidos. ¿Qué modalidad de despliegue debes seleccionar?

- A) Implementación en clúster dedicado de Azure Kubernetes Service (AKS) con nodos Spot.
- B) Serverless API (Pago por uso / MaaS) desde el catálogo de modelos de Foundry.
- C) Máquina virtual de la serie N con GPU Nvidia A100 gestionada por Azure Automation.
- D) Contenedor Docker local exportado a un pendrive USB cifrado con BitLocker.

---

#### Pregunta 3
Un equipo de desarrollo implementa una aplicación de producción que invoca un modelo en Azure OpenAI. Desean evitar que el modelo se actualice automáticamente cuando Microsoft publique una versión menor más reciente, ya que cualquier cambio no probado podría alterar el comportamiento de las respuestas generadas. ¿Qué política de versión de modelo deben configurar en la implementación?

- A) Auto-update to latest (Actualización automática a la última versión disponible).
- B) Eliminar el nombre del modelo en la solicitud HTTP.
- C) Fijar la versión específica del modelo (Exact version pinning) seleccionando manualmente la versión deseada.
- D) Configurar el parámetro seed a -1 en el SDK de Python.

---

#### Pregunta 4
Una empresa desea habilitar la auditoría forense para conocer qué identidades de Entra ID realizan inferencias contra sus implementaciones en Microsoft Foundry, qué endpoints consumen y si alguna petición fue rechazada por falta de permisos RBAC. ¿Qué recurso de observabilidad y diagnóstico se debe configurar?

- A) Azure Bastion con registro de teclado por hardware.
- B) Descarga manual semanal del archivo syslog de la máquina virtual del cliente.
- C) Un buzón de correo compartido de Exchange Online donde cada usuario envíe copia de sus peticiones.
- D) Configuración de diagnóstico en el recurso de Azure enviando los registros de auditoría y métricas a un área de trabajo de Azure Log Analytics.

---

#### Pregunta 5
Necesitas crear un rol personalizado de Azure RBAC para un grupo de ingenieros de calidad. Deben tener permisos para visualizar métricas, revisar los resultados de evaluación y listar las implementaciones en el proyecto de Foundry, pero no deben poder leer el contenido de los prompts de inferencia de otros usuarios ni crear implementaciones de modelos. ¿Qué definición de acción describe mejor este permiso?

- A) Otorgar permisos Microsoft.CognitiveServices/accounts/read y Microsoft.MachineLearningServices/workspaces/experiments/read en el rol personalizado.
- B) Asignar el rol Owner sobre toda la suscripción de Azure.
- C) Asignar permisos Microsoft.CognitiveServices/*/write exclusivamente.
- D) Deshabilitar Microsoft Entra ID y utilizar autenticación por archivo de contraseñas htpasswd.

---

#### Pregunta 6
Al conectar Microsoft Foundry con un servicio de Azure AI Search para un sistema RAG, la cuenta de almacenamiento que almacena los documentos sin procesar tiene su firewall configurado para denegar el tráfico público. ¿Cómo se permite de forma segura que el servicio de indexación de Azure AI Search acceda a los blobs?

- A) Abrir los puertos 21 y 23 en el router de la oficina central.
- B) Habilitar la opción 'Permitir que los servicios de Microsoft de confianza accedan a esta cuenta de almacenamiento' o utilizar un Punto de Conexión Privado administrado.
- C) Publicar el token SAS de la cuenta de almacenamiento en el tablón de anuncios de la empresa.
- D) Cambiar el protocolo de almacenamiento de HTTPS a HTTP plano.

---

#### Pregunta 7
Un equipo de ciencia de datos evalúa la calidad de un modelo RAG utilizando el evaluador de Groundedness de Azure AI Studio / Foundry. ¿Cuáles son los tres campos obligatorios que debe contener cada registro del conjunto de datos de prueba para calcular esta métrica?

- A) timestamp, model_serial y gpu_temperature.
- B) username, password y ip_address.
- C) query (consulta del usuario), context (documentos de contexto recuperados) y response (respuesta generada por el modelo).
- D) prompt_length, completion_cost y http_status.

---

#### Pregunta 8
Una empresa necesita imputar los costes mensuales generados por el consumo de inferencia de modelos en Microsoft Foundry a tres centros de costes diferentes (Ventas, I+D y Operaciones). ¿Cuál es la estrategia recomendada por Microsoft para la gestión financiera en la nube (FinOps)?

- A) Calcular los costes a ojo dividiendo la factura global de Azure a partes iguales cada mes.
- B) Obligar a cada departamento a pagar en efectivo las facturas de cómputo en la sucursal de Microsoft.
- C) Crear tres tarjetas de crédito distintas e introducirlas en tres scripts de Python locales.
- D) Asignar etiquetas (Tags) de Azure como 'CentroDeCostes' a nivel de AI Project y recursos asociados, y analizar el desglose en Microsoft Cost Management.

---

#### Pregunta 9
En un clúster de producción que atiende a miles de clientes, una aplicación recibe ocasionalmente errores de cuota superada. Para asegurar disponibilidad ininterrumpida sin comprar hardware dedicado excesivo, ¿qué patrón de arquitectura multinivel se recomienda implementar en la capa de inferencia?

- A) Un patrón de conmutación por error (Failover) donde la aplicación intenta primero la implementación Global Standard y conmuta a una región secundaria o despliegue de respaldo si recibe un código HTTP 429.
- B) Un bucle infinito sincrónico que bloquee el hilo de ejecución principal de la aplicación web.
- C) Desconectar a todos los usuarios del sistema cuando se detecte el primer error 429.
- D) Reiniciar el servicio de DNS del proveedor de internet local.

---

#### Pregunta 10
Un desarrollador necesita automatizar la creación y prueba de un flujo de Prompt flow en Microsoft Foundry mediante un script en Python. ¿Qué paquete oficial del SDK debe importar para orquestar y ejecutar estos flujos programáticamente?

- A) win32com.client
- B) promptflow y azure-ai-projects
- C) django.shortcuts
- D) turtle

---

#### Pregunta 11
Una solución hospitalaria utiliza Azure OpenAI para analizar historiales médicos. Por directiva de gobierno de TI, las credenciales no deben renovarse manualmente por administradores humanos para evitar olvidos o filtraciones. ¿Qué característica de Azure garantiza la rotación automática de credenciales?

- A) Utilizar siempre la misma clave fija de suscripción sin cambiarla nunca.
- B) Escribir las contraseñas en un bloc de notas compartido con recordatorios en el calendario.
- C) Identidades Administradas de Microsoft Entra ID (Managed Identities), que gestionan y rotan automáticamente sus credenciales sin intervención humana.
- D) Enviar la contraseña por correo electrónico cifrado al administrador del sistema cada 30 días.

---

#### Pregunta 12
Al desplegar un AI Hub en una suscripción corporativa, se observa que el recurso de Azure Storage Account asociado no permite la eliminación accidental de contenedores y datos históricos durante 14 días. ¿Qué directiva de almacenamiento garantiza esta protección contra borrado?

- A) Desconectar los cables de red del centro de datos durante los fines de semana.
- B) Formatear los discos duros virtuales en formato FAT32.
- C) Desactivar las copias de seguridad automáticas de Azure Backup.
- D) Soft Delete (Eliminación temporal) para blobs y contenedores habilitada en la cuenta de almacenamiento.

---

### Dominio 2: Implementar IA Generativa y soluciones con Agentes

#### Pregunta 13
En una llamada a la API de Chat Completions, necesitas evitar terminantemente que el modelo genere una palabra prohibida o un token específico (por ejemplo, el nombre de una marca competidora). Sabes cuál es el ID numérico de ese token en el vocabulario del tokenizer. ¿Qué parámetro de la API de inferencia debes configurar con un valor de -100 para censurar ese token por completo?

- A) logit_bias
- B) max_tokens
- C) temperature
- D) presence_penalty

---

#### Pregunta 14
Una aplicación de asistente conversacional gestiona diálogos muy largos que superan la ventana de contexto de 128.000 tokens del modelo. En lugar de descartar abruptamente los mensajes más antiguos, deseas que el sistema resuma automáticamente la conversación previa y mantenga las directrices clave. ¿Qué estrategia de gestión de memoria conversacional es esta?

- A) Aumento forzado de la memoria RAM del servidor web.
- B) Buffer de resumen conversacional (Conversation Summary Buffer).
- C) Eliminar el System Prompt para ganar espacio en cada turno.
- D) Duplicar el texto de la última pregunta 5 veces.

---

#### Pregunta 15
Al crear un agente con Azure AI Agent Service, necesitas que el agente busque y consulte archivos PDF internos cargados previamente en la plataforma sin tener que desplegar un servicio independiente de Azure AI Search. ¿Qué herramienta integrada (built-in tool) de la API de Agentes debes asociar?

- A) Azure Translator Tool.
- B) Code Interpreter Tool.
- C) File Search Tool (con almacenes de vectores / Vector Stores gestionados).
- D) Custom Vision Tool.

---

#### Pregunta 16
Estás desarrollando un agente con Semantic Kernel en Python. Deseas dotar al agente de una función local para consultar la cotización de divisas en un banco central. ¿Cómo se registra esta función en el kernel de Semantic Kernel para que el LLM pueda invocarla como un plugin?

- A) Guardando la función en un archivo de texto con extensión .bat.
- B) Convirtiendo la función en una imagen GIF e insertándola en el código HTML.
- C) Compilando la función en código ensamblador para Windows 98.
- D) Decorando la función con el decorador @kernel_function y registrando la clase en el kernel mediante kernel.add_plugin().

---

#### Pregunta 17
En un sistema RAG que utiliza Azure AI Search con Búsqueda Híbrida (Hybrid Search), ¿qué algoritmo matemático estandarizado combina y pondera las listas de resultados procedentes de la búsqueda léxica (BM25) y de la búsqueda vectorial (HNSW)?

- A) Reciprocal Rank Fusion (RRF).
- B) Regresión lineal simple por mínimos cuadrados.
- C) Cifrado asimétrico RSA-4096.
- D) Algoritmo de Dijkstra para caminos mínimos.

---

#### Pregunta 18
Para mejorar la precisión de un sistema RAG en manuales técnicos densos, necesitas que la búsqueda vectorial encuentre fragmentos pequeños y precisos (ej. 200 tokens), pero que al inyectar el contexto en el System Prompt del modelo se entregue la sección o párrafo superior completo (ej. 1.000 tokens). ¿Qué técnica avanzada de indexación RAG resuelve esto?

- A) Eliminar todas las vocales del texto para ahorrar tokens de entrada.
- B) Fragmentación jerárquica o relación Padre-Hijo (Parent-Child / Hierarchical Chunking).
- C) Guardar los fragmentos en una hoja de cálculo sin fórmulas.
- D) Indexar únicamente las fechas de modificación del archivo.

---

#### Pregunta 19
Deseas que Azure AI Search se encargue automáticamente de fragmentar los documentos subidos a Azure Blob Storage, llamar al modelo de embeddings text-embedding-3 de Azure OpenAI para generar los vectores y persistirlos en el índice, sin necesidad de escribir código Python externo. ¿Qué funcionalidad de Azure AI Search proporciona este flujo automatizado?

- A) Una macro en Visual Basic para Aplicaciones (VBA) en Excel.
- B) Un procedimiento almacenado en SQL Server 2008.
- C) Vectorización integrada (Integrated Vectorization) mediante un Indexador y un conjunto de habilidades (Skillset) con AzureOpenAIEmbeddingSkill.
- D) Un script en Perl ejecutado desde un disquete.

---

#### Pregunta 20
En un sistema multiagente que implementa el patrón de Debate o Grupo de Discusión (Group Chat), varios agentes con diferentes perspectivas (Seguridad, Negocio, Legal) discuten una propuesta. ¿Qué mecanismo se utiliza para determinar de forma inteligente cuál de los agentes debe hablar en el siguiente turno de conversación?

- A) El agente que consuma más electricidad en el centro de datos tiene prioridad.
- B) Una tirada de dados física transmitida por webcam en directo.
- C) El agente cuyo nombre tenga menos letras habla siempre primero.
- D) Un agente o modelo evaluador que actúa como selector de turnos (Selector / Round-Robin guiado por modelo) analizando el estado del diálogo.

---

#### Pregunta 21
Un agente financiero tiene la capacidad de ejecutar transferencias bancarias mediante una herramienta (Tool). Por motivos de gobernanza y prevención de fraude, la transferencia no debe ejecutarse de forma 100% autónoma, sino que requiere la aprobación explícita de un supervisor humano antes de materializarse. ¿Qué patrón de diseño agéntico se debe implementar?

- A) Flujo de aprobación con humano en el bucle (Human-in-the-loop approval workflow).
- B) Aumentar la temperatura a 2.0 para que el modelo decida al azar.
- C) Eliminar la herramienta de transferencia y hacer que el agente invente los números de cuenta.
- D) Configurar el agente para que trabaje exclusivamente a las 3 de la madrugada.

---

#### Pregunta 22
Bajo la especificación del protocolo Model Context Protocol (MCP), ¿cuál es la diferencia fundamental entre un 'Resource' (Recurso) y una 'Tool' (Herramienta)?

- A) Un Resource es un archivo de imagen y una Tool es un cable de red.
- B) Un Resource es un origen de datos pasivo y de solo lectura identificado por una URI, mientras que una Tool es una función ejecutable con parámetros que puede realizar cambios o acciones en el mundo real.
- C) Un Resource solo funciona en Windows y una Tool solo funciona en Android.
- D) No existe ninguna diferencia; son términos idénticos en la especificación MCP.

---

#### Pregunta 23
En el protocolo A2A (Agent-to-Agent), cuando un usuario decide cancelar una tarea que un agente remoto está ejecutando en segundo plano, ¿qué método debe invocar el controlador de la aplicación en el agente ejecutor?

- A) Enviar un mensaje de chat con el texto 'alto ahí por favor'.
- B) Desconectar el cable de alimentación del servidor en la nube.
- C) El método cancel() del AgentExecutor para liberar recursos y notificar la cancelación de la tarea.
- D) Formatear la base de datos de producción.

---

#### Pregunta 24
Al diseñar un prompt para un modelo generativo, necesitas estructurar ejemplos Few-Shot. Según las mejores prácticas de OpenAI y Microsoft, ¿cuál es la forma canónica más efectiva de proporcionar estos ejemplos en la API de Chat Completions?

- A) Enviar los ejemplos en el encabezado HTTP User-Agent.
- B) Escribir todos los ejemplos en una sola palabra sin espacios.
- C) Subir los ejemplos en un archivo ejecutable .exe.
- D) Incorporar pares alternados de mensajes ficticios con roles 'user' y 'assistant' simulando interacciones previas exitosas.

---

#### Pregunta 25
Un agente autónomo consulta una API del clima mediante Function Calling. La API externa devuelve un error temporal HTTP 503 (Servicio no disponible). En lugar de rendirse o alucinar el clima, el agente analiza el error, decide esperar 2 segundos y vuelve a intentar la llamada. ¿Qué capacidad agéntica avanzada representa este comportamiento?

- A) Bucle de autorreflexión y manejo adaptativo de errores (Self-critique and Reflection loop).
- B) Corrupción de memoria en el stack de la GPU.
- C) Fallo irrecuperable de software que requiere formatear el equipo.
- D) Ataque de fuerza bruta contra el servidor de origen.

---

#### Pregunta 26
Al preparar un dataset para Fine-Tuning de un modelo en Azure OpenAI, ¿cuál es el requisito mínimo obligatorio sobre la cantidad de ejemplos conversacionales que recomienda Microsoft para que el ajuste fino sea efectivo y comience a mostrar resultados apreciables?

- A) Exactamente 1 ejemplo de una sola línea.
- B) Al menos 50 a 100 ejemplos de alta calidad en formato JSONL.
- C) Un millón de archivos de texto sin formato.
- D) No se necesitan ejemplos, solo una imagen del logotipo corporativo.

---

#### Pregunta 27
En una arquitectura RAG, un usuario pregunta: '¿Qué garantía tiene mi compra?'. En turnos anteriores había mencionado que compró un patinete eléctrico modelo Titan-X. Si el sistema envía únicamente la pregunta aislada al buscador vectorial, se perderá el contexto del producto. ¿Qué técnica previa a la búsqueda resuelve este problema?

- A) Traducir la pregunta al latín y luego al inglés.
- B) Borrar todo el historial de la conversación antes de buscar.
- C) Reescritura o reformulación de consultas (Query Rewriting / Expansion) utilizando el historial previo para generar una consulta independiente contextualizada.
- D) Buscar en Google directamente en lugar de en Azure AI Search.

---

### Dominio 3: Implementar IA Responsable y Content Safety

#### Pregunta 28
En Azure AI Content Safety, ¿cuál es la diferencia entre los filtros para ataques de Jailbreak directos (Prompt Shields) y las defensas contra ataques de inyección indirecta?

- A) No existe ninguna diferencia; son nombres comerciales alternativos para la misma función.
- B) Los filtros de Jailbreak son de pago y los de inyección indirecta son gratuitos.
- C) Los filtros de Jailbreak solo funcionan para texto en inglés y los de inyección indirecta solo para números.
- D) Los filtros de Jailbreak analizan los prompts introducidos directamente por el usuario en el chat, mientras que los filtros de inyección indirecta analizan documentos y contenidos procedentes de orígenes externos no fiables que se incorporan al contexto.

---

#### Pregunta 29
Una aplicación médica de salud mental detecta mediante Content Safety que un usuario está introduciendo mensajes asociados a autolesiones o suicidio con nivel de severidad Alto (High). Según las guías de diseño de IA Responsable de Microsoft, ¿cuál es la respuesta y acción adecuada que debe implementar el sistema?

- A) Bloquear la generación de contenido perjudicial y presentar de inmediato un mensaje de ayuda empático con números de teléfono de asistencia en crisis y líneas de prevención locales.
- B) Desconectar el router de la casa del usuario mediante un comando remoto.
- C) Emitir una respuesta con tono sarcástico y burlón.
- D) Ignorar el mensaje y generar un poema sobre la naturaleza.

---

#### Pregunta 30
Un desarrollador desea verificar si una imagen subida por un cliente a un portal de soporte contiene escenas sangrientas, violencia explícita o contenido gore antes de procesarla. ¿Qué API y categoría de Azure AI Content Safety debe consultar?

- A) La API de Azure Speech en la categoría Audio.
- B) La API de análisis de imágenes de Content Safety en la categoría Violence.
- C) El traductor de texto en modo documento.
- D) La API de detección de caras de Face API.

---

#### Pregunta 31
Para verificar la seguridad y robustez de un nuevo copiloto antes de abrirlo al público, el equipo de ciberseguridad lleva a cabo un ejercicio de 'Red Teaming' automatizado utilizando herramientas open-source de Microsoft. ¿Qué framework oficial de código abierto está diseñado para ejecutar ataques adversariales sistemáticos contra modelos generativos?

- A) Internet Explorer 6.
- B) Microsoft Paint 3D.
- C) PyRIT (Python Risk Identification Tool for generative AI).
- D) Notepad++.

---

#### Pregunta 32
Deseas verificar en tiempo real si el modelo generativo de tu aplicación RAG ha introducido afirmaciones no respaldadas (alucinaciones) antes de entregar la respuesta final al usuario, cancelando la entrega si no está fundamentada. ¿Qué API especializada ofrece Azure AI Content Safety para esta verificación en caliente?

- A) Virtual Machine Scale Sets API.
- B) Azure Blob Storage Lifecycle API.
- C) Network Interface Reset API.
- D) Grounding Detection API (API de detección de fundamentación en tiempo real).

---

#### Pregunta 33
El principio de Inclusión (Inclusiveness) de la IA Responsable exige que las soluciones de inteligencia artificial sean accesibles y beneficien a todas las personas. ¿Cuál de las siguientes acciones refleja la aplicación práctica de este principio en un asistente conversacional?

- A) Garantizar que la solución soporte lectores de pantalla para personas con discapacidad visual, proporcione subtítulos y ofrezca soporte multilingüe accesible.
- B) Exigir una conexión de fibra óptica simétrica de 1 Gbps para poder abrir el sitio web.
- C) Permitir el acceso al chatbot únicamente a personas con estudios universitarios en informática.
- D) Diseñar la interfaz de usuario con letras amarillas sobre fondo blanco brillante.

---

#### Pregunta 34
Bajo la normativa europea de protección de datos (RGPD), un ciudadano ejerce su 'derecho al olvido' solicitando que se eliminen todas sus conversaciones e información personal de los registros de un asistente de IA. ¿Cómo debe responder la arquitectura del sistema?

- A) Ignorar la petición ya que la inteligencia artificial está exenta de leyes de privacidad.
- B) Localizar y purgar todos los registros de chat, historiales de Threads y fragmentos vectoriales asociados al identificador del usuario en los almacenes de datos y Azure AI Search.
- C) Eliminar todo el código fuente del repositorio de GitHub.
- D) Publicar el expediente del usuario en una red social pública.

---

### Dominio 4: Implementar soluciones de análisis de texto y voz

#### Pregunta 35
Una empresa de atención al cliente recibe miles de correos diarios y necesita clasificarlos automáticamente en múltiples categorías no excluyentes (por ejemplo: un mismo correo puede pertenecer simultáneamente a 'Facturación', 'Reclamación' y 'Urgente'). ¿Qué tipo de modelo de Azure AI Language se debe entrenar en Language Studio?

- A) Modelo precompilado de tarjetas de visita.
- B) Clasificación de texto de etiqueta única (Single-label).
- C) Clasificación de texto personalizada multietiqueta (Custom Multi-label Text Classification).
- D) Reconocimiento de imágenes con Custom Vision.

---

#### Pregunta 36
En un modelo de Conversational Language Understanding (CLU), cuando un usuario escribe una frase que no tiene ninguna relación con los servicios que ofrece la empresa (por ejemplo: '¿Cuál es la distancia a la Luna?' en un bot de pizzería), ¿a qué intención especial predeterminada debe asignar el modelo este enunciado?

- A) El servidor debe desconectarse automáticamente.
- B) A la primera intención de la lista por orden alfabético.
- C) A la intención Pedir_Pizza con confianza del 100%.
- D) A la intención None (Ninguna).

---

#### Pregunta 37
Un banco implementa autenticación biométrica telefónica para sus clientes. El sistema debe comprobar si la voz que está hablando por el teléfono coincide con el perfil de voz registrado del titular de la cuenta antes de transferir dinero. ¿Qué capacidad de Azure AI Speech proporciona esta verificación acústica biométrica?

- A) Verificación de hablante (Speaker Verification).
- B) Detección de idioma automática.
- C) Traducción de voz en streaming.
- D) Síntesis de voz con voz neuronal.

---

#### Pregunta 38
Estás desarrollando un altavoz inteligente corporativo con Azure AI Speech. El dispositivo debe permanecer en reposo hasta que un empleado diga en voz alta la frase de activación 'Hola Contoso'. ¿Qué tecnología permite detectar esta palabra clave de forma local en el dispositivo con muy bajo consumo de energía?

- A) Transcripción por lotes de 10 horas en la nube.
- B) Reconocimiento de palabras clave (Keyword Recognition / Wake Word).
- C) Llamada síncrona a la API de Document Intelligence.
- D) Transmisión continua de vídeo 4K por satélite.

---

#### Pregunta 39
Al generar archivos de audio mediante Text-to-Speech con lenguaje SSML, deseas modificar el tono (pitch) de la voz haciéndola ligeramente más aguda, y acelerar la velocidad de locución (rate) un 20%. ¿Qué elemento XML de SSML contiene estos atributos prosódicos?

- A) <marquee behavior="scroll">...</marquee>
- B) <blink speed="fast">...</blink>
- C) <prosody rate="+20%" pitch="+5Hz">...</prosody>
- D) <audio volume="max">...</audio>

---

#### Pregunta 40
Una conferencia internacional retransmite un discurso pronunciado en español. Necesitas que la aplicación traduzca el audio en tiempo real y emita simultáneamente la transcripción en texto traducida al inglés, francés y alemán dentro de la misma sesión continua. ¿Qué clase del SDK de Azure AI Speech gestiona este flujo multitraducción?

- A) AudioConfig apuntando a un disquete vacío.
- B) SpeechSynthesizer en modo monoaural.
- C) IntentRecognizer con tres claves de API diferentes.
- D) TranslationRecognizer configurado con múltiples idiomas de destino añadidos mediante add_target_language().

---

#### Pregunta 41
En una solución de clasificación de documentos médicos, necesitas que la API de análisis de texto extraiga no solo entidades clínicas, sino también las relaciones entre ellas (por ejemplo: asociar un síntoma específico con un medicamento prescrito y su dosis). ¿Qué servicio especializado de Azure AI Language está diseñado para este dominio?

- A) Text Analytics for Health (Análisis de texto para el sector sanitario).
- B) Azure AI Video Indexer.
- C) Custom Vision Object Detection.
- D) Bing Web Search API.

---

#### Pregunta 42
Un bot de soporte técnico analiza el sentimiento de las conversaciones de chat en vivo. Si el cliente expresa un sentimiento intensamente negativo y frustrado durante dos turnos consecutivos, el bot debe detener la conversación automatizada y derivar inmediatamente la sesión a un agente humano en el software de contact center. ¿Qué patrón de integración arquitectónica describe esta acción?

- A) Bloqueo de la tarjeta de crédito del cliente para evitar que vuelva a escribir.
- B) Desvío condicional de llamadas (Escalation / Human Handoff) basado en umbrales de puntuación de sentimiento.
- C) Reinicio del servidor web cada vez que un cliente se enfade.
- D) Enviar un correo insultante al cliente de forma automática.

---

### Dominio 5: Implementar soluciones de visión y extracción de documentos

#### Pregunta 43
Una cadena de grandes superficies comerciales necesita monitorizar las cámaras de seguridad para medir cuántas personas cruzan una línea virtual de acceso y cuánto tiempo esperan los clientes en la cola de caja, respetando la privacidad de las personas sin almacenar fotos de rostros en disco. ¿Qué funcionalidad de Azure AI Vision está diseñada para el análisis de flujos de personas en espacios físicos?

- A) Traducción de voz simultánea.
- B) Análisis de contenido de odio en texto.
- C) Spatial Analysis (Análisis espacial en contenedores perimetrales).
- D) Generación de logotipos con DALL-E.

---

#### Pregunta 44
Un sistema de mantenimiento industrial utiliza el modelo multimodal GPT-4o para inspeccionar imágenes de motores de aviación. El ingeniero envía dos fotografías tomadas en días consecutivos y pregunta: '¿Qué diferencia visual apreciable existe en el álabe número 4 entre la foto 1 y la foto 2?'. ¿Cómo se estructura la llamada al modelo para permitir este razonamiento comparativo?

- A) Convertir las imágenes a código binario y pegarlo en el System Prompt.
- B) Enviando una foto por fax al soporte técnico de Azure.
- C) Imprimiendo ambas fotos y escaneándolas con un teléfono móvil.
- D) Enviando un único mensaje en el array de mensajes que contenga múltiples bloques de tipo image_url junto con el texto de la consulta del usuario.

---

#### Pregunta 45
Un bufete de abogados recibe miles de páginas escaneadas al día que combinan contratos de arrendamiento, nóminas y declaraciones juradas en un único lote desordenado. Antes de extraer los datos específicos, necesitan que un sistema clasifique automáticamente cada página en su tipo de documento correspondiente. ¿Qué modelo de Azure AI Document Intelligence está diseñado para clasificar lotes documentales?

- A) Modelo clasificador personalizado (Custom Document Classifier).
- B) Modelo de traducción de audio a texto.
- C) Modelo de detección de marcas de agua.
- D) Algoritmo de compresión ZIP.

---

#### Pregunta 46
Una empresa de gestión de alquileres de vehículos recibe contratos mercantiles complejos. Necesitan extraer de forma automática los nombres de las partes contratantes, las cláusulas de rescisión, las fechas de vigencia y las firmas legales. ¿Qué modelo precompilado de Document Intelligence está especializado en acuerdos y contratos?

- A) prebuilt-receipt
- B) prebuilt-contract
- C) prebuilt-idDocument
- D) prebuilt-currency

---

#### Pregunta 47
Al extraer tablas de un documento técnico escaneado mediante el modelo prebuilt-layout de Document Intelligence, observas que algunas celdas combinadas abarcan tres columnas. ¿Qué propiedades del objeto TableCell devuelto por la API proporcionan esta estructura geométrica tabular?

- A) red, green, blue y alpha.
- B) latitude, longitude y altitude.
- C) rowIndex, columnIndex, rowSpan y columnSpan.
- D) font_size, line_height y text_color.

---

#### Pregunta 48
Al procesar un documento en Document Intelligence, necesitas que la lectura del texto respete el orden natural de lectura de columnas periodísticas o folletos (primero toda la columna izquierda de arriba a abajo, y luego la columna derecha), en lugar de leer horizontalmente cruzando las dos columnas. ¿Qué parámetro de configuración del análisis debes establecer?

- A) pages="all"
- B) readingOrder="horizontal_only"
- C) language="latin"
- D) readingOrder="natural"

---

#### Pregunta 49
En un sistema RAG multimodal, una empresa de arquitectura técnica indexa miles de planos y diagramas de redes eléctricas. Un usuario formula una pregunta sobre el conexionado de un disyuntor mostrado en uno de los esquemas gráficos. ¿Cómo se representan estos diagramas en el índice de Azure AI Search para permitir su recuperación semántica?

- A) Generando descripciones enriquecidas mediante un LLM multimodal y vectorizando tanto el texto descriptivo como los embeddings visuales generados por el modelo Florence.
- B) Guardando las imágenes en formato BMP en una carpeta compartida sin índice.
- C) Eliminando todos los diagramas y dejando únicamente el texto en blanco.
- D) Convirtiendo los archivos a formato de audio WAV.

---

#### Pregunta 50
Deseas construir una solución en Microsoft Foundry que reciba manuales de reparación en PDF y genere automáticamente vídeos explicativos breves con instrucciones paso a paso para los técnicos de campo. ¿Qué servicio o modelo de generación audiovisual de Azure permite sintetizar vídeo a partir de prompts textuales e imágenes de referencia?

- A) Azure Virtual Network Gateway.
- B) Windows Movie Maker clásico.
- C) Microsoft Excel 2003.
- D) Modelos y herramientas de generación de vídeo (Video Generation workflows) en Microsoft Foundry.

---

## 🎯 PARTE 2: SOLUCIONARIO TÉCNICO Y JUSTIFICACIONES DETALLADAS

| N.º | Dominio | Opción Correcta | Concepto Evaluado y Justificación Oficial del Examen |
| :---: | :---: | :---: | :--- |
| **1** | Dominio 1 | **A** | En Microsoft Foundry, las implementaciones de modelos en cada AI Project permiten definir cuotas específicas de TPM/RPM independientes, garantizando que un proyecto no sature el límite total asignado a otros proyectos de producción dentro del mismo Hub. |
| **2** | Dominio 1 | **B** | La modalidad Serverless API (Model-as-a-Service / MaaS) en Microsoft Foundry permite consumir modelos de terceros líderes (como Meta Llama o Mistral) como APIs sin servidor facturadas por token, sin tener que aprovisionar ni mantener máquinas virtuales dedicadas. |
| **3** | Dominio 1 | **C** | Al fijar una versión específica (pinning) en la implementación de Azure OpenAI, se garantiza que el despliegue no sufra variaciones automáticas cuando se publiquen revisiones menores o parches de modelo, garantizando estabilidad en producción. |
| **4** | Dominio 1 | **D** | La configuración de diagnóstico (Diagnostic Settings) en los recursos cognitivos y de Foundry permite enviar registros de auditoría, solicitudes de API y respuestas de error hacia Azure Log Analytics para su análisis centralizado mediante KQL. |
| **5** | Dominio 1 | **A** | Un rol personalizado con acciones '*/read' sobre Cognitive Services y Machine Learning Services permite inspeccionar la configuración, proyectos y métricas sin otorgar permisos de ejecución de inferencia o escritura ('*/write'). |
| **6** | Dominio 1 | **B** | La excepción de servicios de confianza de Microsoft (Trusted Microsoft Services bypass) o los Private Endpoints administrados permiten la comunicación segura entre Azure AI Search y Azure Storage sin abrir la cuenta a internet pública. |
| **7** | Dominio 1 | **C** | El evaluador de Groundedness (Fundamentación) requiere la consulta original ('query'), los fragmentos recuperados ('context') y la salida del modelo ('response') para determinar si el modelo se mantuvo fiel a las fuentes o alucinó. |
| **8** | Dominio 1 | **D** | El etiquetado estructurado con Tags de Azure ('CentroDeCostes=Ventas') en los recursos de Foundry y proyectos permite filtrar y agrupar informes de gastos exactos en Microsoft Cost Management para facturación cruzada. |
| **9** | Dominio 1 | **A** | Implementar un patrón de resiliencia con conmutación por error (Failover) a un despliegue secundario en otra región ante un error 429 garantiza alta disponibilidad durante picos imprevistos de demanda. |
| **10** | Dominio 1 | **B** | El paquete oficial 'promptflow' junto con 'azure-ai-projects' es la librería del SDK de Microsoft para definir, probar, evaluar y ejecutar canalizaciones de Prompt flow desde Python y pipelines de CI/CD. |
| **11** | Dominio 1 | **C** | Las Identidades Administradas (Managed Identities) de Entra ID son administradas internamente por la plataforma de Azure, que rota de forma periódica y transparente los certificados de servicio sin requerir intervención del desarrollador. |
| **12** | Dominio 1 | **D** | La característica Soft Delete (Eliminación temporal) en Azure Storage retiene los blobs y contenedores eliminados durante un período de retención configurable (ej. 14 días), permitiendo su restauración inmediata ante accidentes. |
| **13** | Dominio 2 | **A** | El parámetro 'logit_bias' recibe un diccionario que asocia IDs de tokens con valores entre -100 y 100. Un sesgo de -100 descarta matemáticamente el token de la distribución de probabilidad, impidiendo que sea emitido. |
| **14** | Dominio 2 | **B** | La técnica Conversation Summary Buffer emplea una llamada previa al modelo para condensar los turnos pasados en un resumen ejecutivo que se inyecta en el contexto, preservando la memoria sin desbordar los límites de tokens. |
| **15** | Dominio 2 | **C** | La herramienta nativa File Search en Azure AI Agent Service permite adjuntar almacenes vectoriales (Vector Stores) gestionados automáticamente por la plataforma para fragmentar, indexar y recuperar información de archivos sin infraestructura externa. |
| **16** | Dominio 2 | **D** | En Semantic Kernel (Python), las herramientas y plugins nativos se definen decorando los métodos de Python con '@kernel_function' y agregando el objeto plugin al kernel mediante 'kernel.add_plugin()'. |
| **17** | Dominio 2 | **A** | Azure AI Search utiliza Reciprocal Rank Fusion (RRF) para consolidar los rankings independientes de la búsqueda vectorial y la búsqueda tradicional de texto, asignando una puntuación combinada equitativa a cada documento. |
| **18** | Dominio 2 | **B** | La fragmentación Parent-Child indexa fragmentos pequeños ('hijos') para que la búsqueda semántica sea muy específica, pero recupera el fragmento envolvente ('padre') para que el LLM disponga de todo el contexto circundante necesario. |
| **19** | Dominio 2 | **C** | La Vectorización Integrada en Azure AI Search utiliza indexadores y skillsets cognitivos (con AzureOpenAIEmbeddingSkill) para automatizar la extracción de texto, fragmentación y generación de vectores de forma totalmente nativa en la nube. |
| **20** | Dominio 2 | **D** | En patrones de Group Chat en frameworks agénticos (como AutoGen o Semantic Kernel), se utiliza un orquestador que evalúa la conversación y selecciona dinámicamente el agente más capacitado para intervenir a continuación. |
| **21** | Dominio 2 | **A** | Los flujos Human-in-the-loop interrumpen la ejecución del agente cuando este solicita una acción crítica, presentando una solicitud de confirmación al operador humano antes de proceder con el resultado de la herramienta. |
| **22** | Dominio 2 | **B** | En el estándar MCP, los 'Resources' exponen datos estáticos o contextuales estructurados (de solo lectura) mediante esquemas URI, mientras que las 'Tools' son invocables por el LLM para ejecutar lógica y efectos secundarios. |
| **23** | Dominio 2 | **C** | El protocolo A2A define el método cancel() en la interfaz AgentExecutor para gestionar cancelaciones ordenadas de subtareas asíncronas y emitir la actualización de estado correspondiente. |
| **24** | Dominio 2 | **D** | Suministrar ejemplos Few-Shot mediante turnos alternos de mensajes con los roles 'user' y 'assistant' proporciona al modelo una estructura clara de entrada/salida directamente reconocible por el alineamiento de Chat Completions. |
| **25** | Dominio 2 | **A** | El patrón de autorreflexión (Self-reflection / ReAct error recovery) capacita al agente para interpretar las observaciones de fallo de sus herramientas y re-planificar una acción correctiva de forma autónoma. |
| **26** | Dominio 2 | **B** | Aunque el sistema permite iniciar con unos pocos ejemplos, Microsoft y OpenAI recomiendan un mínimo de entre 50 y 100 ejemplos rigurosamente supervisados y de alta calidad para observar mejoras consistentes en el estilo o formato del modelo. |
| **27** | Dominio 2 | **C** | La reescritura de consultas (Query Rewriting) utiliza el LLM en una llamada ultrarrápida para transformar una pregunta ambigua en una consulta autónoma que incorpore el contexto previo (ej. 'Garantía del patinete eléctrico Titan-X'). |
| **28** | Dominio 3 | **D** | Prompt Shields en Azure AI Content Safety cuenta con dos analizadores diferenciados: uno evalúa el prompt del usuario frente a intentos de salto de reglas (User Prompt Attack / Jailbreak) y otro evalúa documentos externos en sistemas RAG (Document Attack / Indirect Prompt Injection). |
| **29** | Dominio 3 | **A** | Las directrices de Microsoft sobre Responsible AI en detección de autolesiones exigen cortar la generación dañina y ofrecer recursos asistenciales de soporte vital inmediatos (números de prevención del suicidio y servicios médicos de emergencia). |
| **30** | Dominio 3 | **B** | Azure AI Content Safety proporciona endpoints específicos para el análisis de imágenes ('/image:analyze') evaluando las cuatro categorías fundamentales, incluida la categoría 'Violence' para material gráfico violento. |
| **31** | Dominio 3 | **C** | PyRIT (Python Risk Identification Tool for generative AI) es el framework abierto de Microsoft utilizado por equipos de Red Teaming para automatizar pruebas de seguridad adversarias contra sistemas de IA generativa. |
| **32** | Dominio 3 | **D** | La API Grounding Detection de Azure AI Content Safety permite contrastar la respuesta generada por el LLM con el texto fuente en tiempo real para determinar si el modelo ha inventado hechos antes de enviar la respuesta al cliente. |
| **33** | Dominio 3 | **A** | El principio de Inclusión promueve que las aplicaciones de IA se diseñen considerando la diversidad humana, incorporando accesibilidad digital (compatibilidad con lectores de pantalla, diversidad funcional y lingüística). |
| **34** | Dominio 3 | **B** | El cumplimiento de normativas de privacidad (RGPD/CCPA) exige que la arquitectura disponga de mecanismos para localizar y eliminar de forma irrevocable los datos personales almacenados en bases de datos, historiales de hilos e índices vectoriales. |
| **35** | Dominio 4 | **C** | Los modelos de Custom Multi-label Text Classification en Azure AI Language permiten asociar una o más clases a un mismo documento, a diferencia de la clasificación de etiqueta única donde las clases son mutuamente excluyentes. |
| **36** | Dominio 4 | **D** | La intención 'None' es la categoría canónica en CLU diseñada específicamente para capturar todas las solicitudes fuera de dominio (*out-of-domain*), permitiendo al bot responder con un mensaje educado de desvío. |
| **37** | Dominio 4 | **A** | Speaker Recognition en Azure AI Speech incluye Speaker Verification (Verificación de Hablante, comprobación 1 a 1 de identidad acústica) y Speaker Identification (Identificación de Hablante en un grupo). |
| **38** | Dominio 4 | **B** | Keyword Recognition permite entrenar y desplegar modelos ligeros de palabra de activación (wake word) que se ejecutan localmente en el procesador del dispositivo para activar la escucha activa solo tras escuchar el comando. |
| **39** | Dominio 4 | **C** | El elemento '<prosody>' en SSML permite ajustar parámetros prosódicos finos como la velocidad ('rate'), la altura tonal ('pitch'), el contorno melódico y el volumen de la voz sintética. |
| **40** | Dominio 4 | **D** | La clase 'TranslationRecognizer' de Azure AI Speech permite agregar múltiples idiomas de destino mediante 'add_target_language()', emitiendo eventos de traducción multilingüe simultáneos a partir de una única fuente de audio de entrada. |
| **41** | Dominio 4 | **A** | Text Analytics for Health es el modelo especializado preentrenado de Azure AI Language que reconoce conceptos clínicos, vincula entidades médicas con ontologías (UMLS, SNOMED) y extrae relaciones semánticas complejas (Dosis -> Fármaco). |
| **42** | Dominio 4 | **B** | El patrón de escalado o derivación a humanos (Human Handoff) utiliza las puntuaciones analíticas de sentimiento como disparador condicional para transferir la sesión a un operador humano antes de que la experiencia de usuario empeore. |
| **43** | Dominio 5 | **C** | Spatial Analysis de Azure AI Vision procesa vídeo en tiempo real en dispositivos perimetrales para contar personas, detectar colas y medir distancias de ocupación sin almacenar identidades biométricas de los sujetos. |
| **44** | Dominio 5 | **D** | La API multimodal de Chat Completions permite incorporar múltiples objetos de tipo 'image_url' (enlaces o imágenes codificadas en base64) dentro de un mismo mensaje, permitiendo al LLM comparar y razonar sobre varias imágenes simultáneas. |
| **45** | Dominio 5 | **A** | El Custom Document Classifier en Azure AI Document Intelligence es un modelo especializado entrenado para categorizar y separar páginas de documentos mixtos antes de enviarlos a modelos de extracción específicos. |
| **46** | Dominio 5 | **B** | 'prebuilt-contract' es el modelo precompilado de Azure AI Document Intelligence entrenado para extraer partes, fechas de ejecución, jurisdicciones legales y cláusulas estándar de documentos contractuales. |
| **47** | Dominio 5 | **C** | En el esquema de salida de tablas de Document Intelligence, cada objeto TableCell especifica su posición inicial ('rowIndex', 'columnIndex') y su extensión en celdas combinadas ('rowSpan', 'columnSpan'). |
| **48** | Dominio 5 | **D** | El parámetro 'readingOrder="natural"' en la API de Document Intelligence instruye al algoritmo de maquetación para que ordene los párrafos siguiendo el flujo de lectura visual humano en documentos multicolumna. |
| **49** | Dominio 5 | **A** | En RAG multimodal, los diagramas se enriquecen mediante modelos de visión que redactan descripciones de su arquitectura interna y se vectorizan con modelos multimodales (Florence), permitiendo búsquedas semánticas precisas. |
| **50** | Dominio 5 | **D** | Las capacidades de diseño e implementación de soluciones de generación de vídeo (Video generation from text prompts and reference media) forman parte de los objetivos oficiales de evaluación del examen AI-103 en Microsoft Foundry. |

---

## 💡 DETALLE DE LAS CLAVES TÉCNICAS DE EXAMEN

### 1. Cuotas de Implementación vs Cuotas de Suscripción
En Microsoft Foundry, los proyectos no deben depender de una cuota de TPM global compartida sin límites. Cada despliegue de modelo permite asignar una cuota máxima individual en miles de TPM, protegiendo los entornos de producción de saturaciones generadas por pruebas en proyectos paralelos.

### 2. Parámetros Avanzados de Inferencia (logit_bias y stop)
Para forzar o prohibir palabras concretas a nivel matemático se utiliza `logit_bias` con valores extremos (-100 a +100). Para detener la emisión de tokens tan pronto como se alcance un delimitador estructurado (como `###`), se utiliza el parámetro `stop`.

### 3. Técnicas Avanzadas de RAG: Parent-Child y Reescritura
En el examen es fundamental dominar la fragmentación jerárquica (Parent-Child), donde los vectores indexados corresponden a fragmentos pequeños pero el contexto suministrado al LLM es el párrafo superior completo. Del mismo modo, la reescritura de consultas (Query Rewriting) contextualiza preguntas ambiguas antes de consultar a Azure AI Search.
