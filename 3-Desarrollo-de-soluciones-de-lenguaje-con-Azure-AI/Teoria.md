# Módulo 3: Desarrollo de Soluciones de Lenguaje y Voz con Azure AI

---

## 📌 Guía Técnica Oficial de Certificación (AI-103)
Este documento recoge de forma exhaustiva todos los conceptos de Procesamiento de Lenguaje Natural (NLP), comprensión conversacional, síntesis y transcripción de voz, integración agéntica y seguridad evaluados en el **Módulo 3** del examen de certificación **Microsoft Certified: Azure AI Apps and Agents Developer Associate**.

---

## 1. Arquitectura y Aprovisionamiento de Servicios Cognitivos

### 1.1 Modalidades de Aprovisionamiento en Azure
Para implementar soluciones de lenguaje y voz, Azure ofrece dos estrategias de recursos en el portal y mediante ARM/Bicep:

```
Opciones de Aprovisionamiento en Azure
├── 1. Recurso Multiservicio (Azure AI Services)
│   ├── Endpoint unificado: https://<nombre>.cognitiveservices.azure.com/
│   ├── Clave y facturación centralizada para Vision, Language, Speech y Translator
│   └── Recomendado para arquitecturas consolidadas que consumen múltiples modalidades
└── 2. Recurso Específico (Single-Service)
    ├── Recursos dedicados: Recurso de "Language" o Recurso de "Speech"
    ├── Clave y endpoint aislados por servicio
    └── Recomendado para aislamiento estricto de costes, cuotas independientes y seguridad granular
```

### 1.2 Autenticación Segura y Clases del SDK
Siguiendo las directrices de seguridad de Microsoft, el acceso en Python se gestiona prioritariamente con **Microsoft Entra ID** e Identidades Administradas:

```python
import os
from azure.identity import DefaultAzureCredential
from azure.ai.textanalytics import TextAnalyticsClient

# Autenticación sin claves estáticas mediante Entra ID
endpoint = os.environ.get("AZURE_LANGUAGE_ENDPOINT")
credential = DefaultAzureCredential()

client = TextAnalyticsClient(endpoint=endpoint, credential=credential)
print("Cliente de Azure AI Language inicializado correctamente.")
```

---

## 2. Azure AI Language: Capacidades Analíticas Preentrenadas

El servicio **Azure AI Language** consolida los antiguos servicios de *Text Analytics*, *QnA Maker* y *LUIS* en una plataforma unificada.

### 2.1 Reconocimiento de Entidades Nombradas (NER)
Identifica y categoriza entidades clave presentes en texto no estructurado:
- **Categorías Estándar:** `Person`, `Location`, `Organization`, `DateTime`, `Quantity` (porcentajes, monedas, números), `URL`, `Email`, `PhoneNumber`.
- **Subcategorías:** Clasificación más profunda (ej. `Location.GPE` para entidades geopolíticas o `DateTime.Date`).
- **Puntuación de Confianza (*Confidence Score*):** Valor entre `0.0` y `1.0` que refleja la certeza probabilística del modelo.

```python
documentos = ["Satya Nadella anunció que Microsoft invertirá 5000 millones de dólares en Madrid el próximo octubre."]

respuesta = client.recognize_entities(documents=documentos)[0]

for entidad in respuesta.entities:
    print(f"Texto: '{entidad.text}' | Categoría: {entidad.category} | Subcategoría: {entidad.subcategory} | Confianza: {entidad.confidence_score:.2f}")
```

---

### 2.2 Detección y Redacción de Información Personal Identificable (PII)

> [!CRITICAL]
> **Aviso de Examen:** El cumplimiento de normativas de privacidad (GDPR, HIPAA) exige que los datos sensibles se anonimicen antes de enviar textos a modelos de lenguaje o repositorios compartidos. Azure AI Language proporciona detección nativa y **redacción de PII**.

- **Categorías Protegidas:** Nombres de pacientes, números de la Seguridad Social (SSN), DNI/NIE, números de tarjeta de crédito (CCN), números de cuenta bancaria (IBAN), direcciones IP y registros médicos.
- **Redacción Automática:** Reemplaza los caracteres sensibles con caracteres de máscara (por defecto asteriscos `*`).

```python
documento_medico = ["El paciente Juan Pérez, con DNI 12345678Z y teléfono 600123456, acudió a urgencias."]

resultado = client.recognize_pii_entities(documents=documento_medico, language="es")[0]

print(f"Texto Redactado: {resultado.redacted_text}")
# Salida: "El paciente **********, con DNI ********* y teléfono *********, acudió a urgencias."
```

---

### 2.3 Análisis de Sentimiento y Minería de Opinión (Opinion Mining)
Evalúa el tono emocional de documentos con granularidad jerárquica:
1. **Nivel Documento:** Puntuación global del texto completo (`Positive`, `Neutral`, `Negative`).
2. **Nivel Oración:** Sentimiento desglosado oración por oración con scores normalizados de 0.0 a 1.0.
3. **Minería de Opinión (*Aspect-based Sentiment*):** Extrae el objetivo concreto de la opinión (*Target*) y la valoración o modificador descriptivo (*Assessment*).

```
Ejemplo de Minería de Opinión:
"La comida del restaurante era deliciosa, pero el camarero fue muy grosero."
├── Target 1: "comida" (Positivo)  <── Assessment: "deliciosa"
└── Target 2: "camarero" (Negativo) <── Assessment: "muy grosero"
```

---

### 2.4 Extracción de Frases Clave y Resumen de Documentos
- **Extracción de Frases Clave (*Key Phrase Extraction*):** Identifica los conceptos más representativos que resumen la temática de un artículo sin necesidad de supervisión previa.
- **Resumen de Texto (*Text Summarization*):**
  - **Resumen Extractivo:** Selecciona y extrae las oraciones originales más importantes del documento.
  - **Resumen Abstractivo:** Utiliza modelos generativos subyacentes para redactar un resumen en lenguaje natural sintetizado.

---

## 3. Comprensión del Lenguaje Conversacional (CLU)

### 3.1 Arquitectura de Modelos CLU
**Conversational Language Understanding (CLU)** reemplaza al servicio heredado LUIS. Permite que las aplicaciones y bots entiendan comandos y solicitudes de usuarios en lenguaje natural estructurándolos en dos pilares:

```
Enunciado del Usuario (Utterance):
"Quiero reservar un billete de tren de Madrid a Barcelona para mañana"
    │
    ├── Intención (Intent): Reservar_Tren
    └── Entidades (Entities):
        ├── Origen: "Madrid"
        ├── Destino: "Barcelona"
        └── Fecha: "mañana" (Resuelto a DateTime estándar)
```

### 3.2 Tipos de Entidades en CLU
1. **Entidades Aprendidas (*Learned*):** El modelo aprende a reconocerlas según el contexto lingüístico a partir de los ejemplos etiquetados.
2. **Entidades de Lista (*List Entities*):** Conjunto estricto de palabras exactas y sinónimos (ej. lista fija de aeropuertos o marcas). No se generalizan por contexto.
3. **Entidades de Expresión Regular (*Regex Entities*):** Patrones fijos para códigos de pedido, números de billete o matrículas.
4. **Entidades Precompiladas (*Prebuilt Entities*):** Modelos nativos de Azure para números, fechas, horas y unidades de medida.

### 3.3 Ciclo de Vida del Modelo en Language Studio
1. **Definición del Esquema:** Declaración de intenciones y entidades.
2. **Etiquetado de Enunciados (*Utterances*):** Proporcionar ejemplos variados de cómo los usuarios formulan las solicitudes.
3. **Entrenamiento:** Elección entre entrenamiento estándar (ligero) o avanzado (red neuronal profunda multilingüe).
4. **Evaluación:** Análisis de la matriz de confusión, precisión (*Precision*), cobertura (*Recall*) y puntuación *F1*.
5. **Despliegue:** Publicación en slots de producción o pruebas (*Staging*) para generar un endpoint de predicción.

---

## 4. Respuesta a Preguntas Personalizada (Custom Question Answering)

### 4.1 Concepto y Orígenes de Datos
Reemplaza al antiguo *QnA Maker*. Permite crear una base de conocimiento (*Knowledge Base*) estructurada en pares de Pregunta-Respuesta (QnA) a partir de:
- **Documentos semiestructurados:** Manuales de usuario, catálogos en PDF, tablas de Word y hojas Excel.
- **Páginas Web y FAQs:** URLs de soporte al cliente con extracción automática de preguntas frecuentes.
- **Pares Manuales:** Preguntas y respuestas redactadas directamente por administradores en Language Studio.

### 4.2 Características Avanzadas para Examen

```
Flujo de Conversación Multiturno (Multi-turn Context)
[Usuario]: "¿Cómo configuro mi cuenta?"
   │
   └── [Bot]: "Puede configurarla desde el panel web o desde la app móvil."
              ├── [Botón Sugerido 1]: "Configurar en Web"
              └── [Botón Sugerido 2]: "Configurar en App Móvil"
                     │
                     └── [Usuario hace clic]: "Configurar en App Móvil"
                            │
                            └── [Bot responde con la guía específica para móviles]
```

- **Conversaciones Multiturno (*Multi-Turn Prompts*):** Permite enlazar respuestas secundarias jerárquicas mediante botones o preguntas de seguimiento contextuales.
- **Charla Informal (*Chit-Chat*):** Inyecta personalidades preconfiguradas para responder a preguntas cotidianas (*"¿Cómo estás?", "¿Quién eres?"*) bajo tonos: *Professional*, *Friendly*, *Comic*, *Witty* o *Caring*.
- **Diccionarios de Sinónimos:** Mejora la cobertura semántica mapeando acrónimos y términos técnicos corporativos.

---

## 5. Azure AI Speech: Servicios de Voz y Audio

### 5.1 Speech-to-Text (STT - Reconocimiento de Voz)
Convierte señales de audio hablado en texto en tiempo real o por lotes.
- **Reconocimiento en Tiempo Real:** Emplea el SDK de Speech mediante flujos de audio (`AudioConfig`) de micrófonos o WebSockets.
- **Transcripción por Lotes (*Batch Transcription*):**
  - Diseñado para procesar terabytes de audio archivado en contenedores de **Azure Blob Storage**.
  - Operación asíncrona mediante peticiones REST que admiten diarización de locutores (*Speaker Diarization* para identificar quién habló en cada momento).
- **Custom Speech:** Adaptación acústica y lingüística del modelo entrenándolo con grabaciones de audio en entornos ruidosos (fábricas, trenes) o vocabulario médico/legal especializado.

```python
import os
import azure.cognitiveservices.speech as speechsdk

# Configuración del servicio de voz
speech_config = speechsdk.SpeechConfig(
    subscription=os.environ.get("SPEECH_KEY"), 
    region=os.environ.get("SPEECH_REGION")
)
speech_config.speech_recognition_language = "es-ES"

# Captura desde micrófono predeterminado
audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)
recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

print("Hable ahora al micrófono...")
resultado = recognizer.recognize_once_async().get()

if resultado.reason == speechsdk.ResultReason.RecognizedSpeech:
    print(f"Texto reconocido: {resultado.text}")
elif resultado.reason == speechsdk.ResultReason.NoMatch:
    print("No se pudo interpretar el audio.")
```

---

### 5.2 Text-to-Speech (TTS - Síntesis de Voz)
Convierte texto digital en audio de alta fidelidad con voces neuronales.
- **Voces Neuronales Precompiladas:** Decenas de idiomas y variantes dialectales (ej. `es-ES-ElviraNeural`, `es-MX-DaliaNeural`).
- **Custom Neural Voice (CNV):** Creación de una voz personalizada basada en la voz real de un actor.
  > [!IMPORTANT]
  > **Requisito Ético Estricto de Examen:** Para entrenar una voz neuronal personalizada, Microsoft exige subir una **declaración de consentimiento verbal grabada** por el actor original autorizando explícitamente el uso de su voz.

#### Lenguaje de Marcado para Síntesis de Voz (SSML):
Permite controlar detalladamente la entonación, pausas, pronunciación fonética y estados emocionales:

```xml
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="es-ES">
    <voice name="es-ES-AlvaroNeural">
        <mstts:express-as style="cheerful">
            ¡Bienvenido a nuestro servicio!
        </mstts:express-as>
        <break time="500ms" />
        Su saldo actual es de 
        <say-as interpret-as="cardinal">1500</say-as> euros.
    </voice>
</speak>
```

---

### 5.3 Speech Translation (Traducción de Voz)
Permite la traducción de audio hablado de forma simultánea:
1. Recibe la señal de audio en el idioma de origen (ej. inglés).
2. Transcribe el texto de entrada.
3. Traduce en tiempo real a uno o varios idiomas de destino.
4. Opcionalmente, sintetiza la voz en el idioma traducido en una única canalización de streaming.

---

## 6. Integración de Servicios de Lenguaje con Agentes y MCP

### 6.1 Servidor MCP de Azure AI Language
En arquitecturas modernas basadas en agentes de **Microsoft Foundry**, el servicio de lenguaje se puede exponer mediante un **Servidor Model Context Protocol (MCP)**:
- Los agentes autónomos pueden invocar herramientas delegadas como:
  - `redact_pii_tool`: Para sanear datos antes de almacenarlos.
  - `extract_sentiment_tool`: Para medir la satisfacción del usuario en un diálogo de soporte técnico y decidir si transferir a un agente humano.
  - `language_detector_tool`: Para enrutar al modelo o agente multilingüe correspondiente.

---

## 7. Resumen de Puntos Clave y Trampas de Examen

| Concepto de Examen | Trampa Habitual de Microsoft | Respuesta Correcta Oficial |
| :--- | :--- | :--- |
| **Protección de Datos Sensibles** | Usar expresiones regulares manuales para buscar DNIs y tarjetas de crédito. | Integrar la función **PII Detection and Redaction** de Azure AI Language. |
| **Consultas Conversacionales** | Usar Azure OpenAI para interpretar intenciones rígidas de menús de bot. | Usar **Conversational Language Understanding (CLU)** para mapear Intenciones y Entidades de forma eficiente y económica. |
| **Bases de Datos de FAQs** | Crear manualmente un índice vectorial desde cero para preguntas y respuestas. | Usar **Custom Question Answering** con extracción directa de documentos y soporte multiturno. |
| **Audio Pesado en Masa** | Realizar llamadas síncronas recurrentes con el SDK de Speech en tiempo real. | Usar **Batch Transcription API** de Azure Speech apuntando a contenedores de Azure Blob Storage. |
| **Entrenamiento de Custom Voice** | Asumir que se puede clonar cualquier voz aportando solo archivos de audio. | Es obligatorio aportar la **declaración verbal de consentimiento** del locutor grabada explícitamente. |
