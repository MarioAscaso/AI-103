# Módulo 4: Extracción de Información a partir de Datos Visuales y Documentos en Azure

---

## 📌 Guía Técnica Oficial de Certificación (AI-103)
Este documento recoge de forma exhaustiva todos los conceptos de análisis visual, visión por ordenador, reconocimiento óptico de caracteres (OCR), procesamiento inteligente de documentos (*Document Intelligence*), modelos multimodales y seguridad evaluados en el **Módulo 4** del examen de certificación **Microsoft Certified: Azure AI Apps and Agents Developer Associate**.

---

## 1. Visión por Computadora y el Modelo Fundacional Florence (Vision 4.0)

### 1.1 Azure AI Vision
El servicio **Azure AI Vision** proporciona algoritmos avanzados preentrenados para procesar imágenes y secuencias de video con el objetivo de extraer metadatos ricos y características semánticas.

```
Capacidades Analíticas de Azure AI Vision
├── 1. Etiquetas y Categorías (Tags & Categories): Identificación de miles de conceptos visuales.
├── 2. Subtítulos (Captions & Dense Captions): Descripciones en lenguaje natural concisas o detalladas.
├── 3. Detección de Objetos (Object Detection): Localización con cuadros delimitadores (Bounding Boxes).
├── 4. Detección de Personas y Marcas (People & Brand Detection): Presencia humana y logotipos corporativos.
└── 5. Moderación Visual: Detección de contenido adulto, sugerente (racy) o sangriento (gory).
```

- **Cuadros Delimitadores (*Bounding Boxes*):** Devuelven coordenadas rectangulares exactas `[x, y, w, h]` relativas al origen superior izquierdo de la imagen para ubicar cada objeto detectado.
- **IA Responsable en Análisis Facial:** La detección de emociones y atributos demográficos faciales está estrictamente restringida por las políticas de IA Responsable de Microsoft para prevenir discriminación y sesgos.

---

### 1.2 Búsqueda Vectorial Multimodal con Florence (Vision 4.0)

El modelo fundacional **Florence** (núcleo de Azure AI Vision 4.0) proyecta imágenes y consultas de texto en un **espacio vectorial común de alta dimensionalidad (Embeddings Multimodales)**.

```
Espacio Vectorial Compartido de Embeddings (Florence)
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   [Vector Imagen: Zapatillas rojas]                         │
│               •                                             │
│               │ (Similitud del Coseno ~ 0.94)               │
│               •                                             │
│   [Vector Texto: "calzado deportivo rojo con cordones"]     │
│                                                             │
│                                                             │
│                                           • [Vector Imagen: │
│                                              Camión azul]   │
└─────────────────────────────────────────────────────────────┘
```

#### Modalidades de Búsqueda Soportadas:
1. **Texto a Imagen (*Text-to-Image Search*):** Un usuario introduce una consulta en lenguaje natural descriptivo (*"hombre con chaqueta impermeable amarilla en la lluvia"*) y el sistema recupera las imágenes cuyos vectores estén más cercanos matemáticamente, sin depender de etiquetas o metadatos manuales.
2. **Imagen a Imagen (*Image-to-Image Search*):** Un cliente sube una fotografía desde su teléfono móvil y el sistema busca en el catálogo de productos de Azure AI Search los artículos visualmente más afines o idénticos.

---

## 2. Reconocimiento Óptico de Caracteres (OCR) y Read API

### 2.1 La Read API de Azure AI Vision
La **Read API** es la tecnología de referencia para extraer texto de imágenes (JPG, PNG, BMP, TIFF) y documentos digitales o escaneados (PDF multipágina).
- **Texto Mixto:** Extrae texto impreso de máquina y caligrafía manuscrita en un único pase.
- **Rotación y Perspectiva:** Corrige automáticamente la inclinación del documento (*deskewing*) y reconoce texto en orientaciones arbitrarias.

---

### 2.2 Arquitectura del Patrón Asíncrono de Dos Fases

> [!IMPORTANT]
> **Pregunta Clave del Examen:** El procesamiento de documentos de múltiples páginas mediante la Read API es una operación de cálculo intensivo, por lo que Azure implementa un **patrón asíncrono con sondeo (*polling*) obligatorio**.

```mermaid
sequenceDiagram
    autonumber
    participant App as Aplicación Cliente (Python)
    participant API as Azure AI Vision (Read API)

    App->>API: POST /computervision/imageanalysis:analyze?features=read (Envía imagen o PDF)
    Note over API: Valida la petición y encola el trabajo.<br/>No procesa el OCR de forma síncrona.
    API-->>App: Retorna HTTP 202 Accepted con cabecera "Operation-Location"
    
    loop Bucle de Sondeo (Polling)
        App->>API: GET a la URL de "Operation-Location"
        API-->>App: Retorna JSON con {"status": "running"}
        Note over App: Espera de 1 segundo (Backoff)
    end

    App->>API: GET a la URL de "Operation-Location"
    API-->>App: Retorna HTTP 200 OK con {"status": "succeeded", "analyzeResult": {...}}
    Note over App: Parsea páginas, bloques, líneas, palabras y coordenadas
```

---

### 2.3 Implementación Completa del Patrón Asíncrono en Python

```python
import os
import time
import requests
from azure.identity import DefaultAzureCredential

# 1. Configuración de credenciales y endpoints
endpoint = os.environ.get("AZURE_VISION_ENDPOINT")
credential = DefaultAzureCredential()
token = credential.get_token("https://cognitiveservices.azure.com/.default").token

url_analisis = f"{endpoint}computervision/imageanalysis:analyze?features=read&api-version=2024-02-01"
cabeceras_iniciales = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

payload = {"url": "https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/printed_text.jpg"}

# 2. Petición POST inicial
respuesta_post = requests.post(url_analisis, headers=cabeceras_iniciales, json=payload)

if respuesta_post.status_code == 202:
    # 3. Extracción de la URL de sondeo desde Operation-Location
    url_operacion = respuesta_post.headers["Operation-Location"]
    print("Documento aceptado. Iniciando sondeo asíncrono...")
    
    cabeceras_sondeo = {"Authorization": f"Bearer {token}"}
    
    # 4. Bucle de sondeo (Polling loop)
    while True:
        respuesta_get = requests.get(url_operacion, headers=cabeceras_sondeo)
        resultado = respuesta_get.json()
        estado = resultado.get("status")
        
        if estado == "succeeded":
            print("Extracción completada con éxito.")
            bloques = resultado["analyzeResult"]["readResult"]["pages"][0]["lines"]
            for linea in bloques:
                print(f"Texto: '{linea['text']}' | Coordenadas: {linea['boundingPolygon']}")
            break
        elif estado == "failed":
            print("Error en el procesamiento del documento.")
            break
        
        time.sleep(1) # Espera activa de sondeo
```

---

## 3. Azure AI Document Intelligence

### 3.1 OCR Clásico vs. Document Intelligence
Mientras que el OCR tradicional se limita a devolver cadenas de texto con sus coordenadas físicas, **Azure AI Document Intelligence** (anteriormente *Form Recognizer*) comprende la **semántica, la jerarquía y la relación estructural** de los datos empresariales:
- Reconoce **pares clave-valor** (ej. `"Fecha de Vencimiento:"` $\rightarrow$ `"31/12/2026"`).
- Extrae **tablas complejas** respetando filas, columnas, cabeceras y celdas combinadas.
- Detecta **marcas de selección** (*checkboxes* marcadas vs. desmarcadas).

---

### 3.2 Modelos Precompilados (Prebuilt Models)

Los modelos precompilados están entrenados por Microsoft sobre millones de documentos estándar internacionales y están listos para consumir sin entrenamiento previo:

| Identificador del Modelo | Tipo de Documento | Campos y Entidades Extraídas Automáticamente |
| :--- | :--- | :--- |
| **`prebuilt-invoice`** | Facturas comerciales | Proveedor, Cliente, NIF/CIF, Fecha de emisión, Fecha de vencimiento, Base imponible, Impuestos (IVA/Tax), Total de la factura, y tabla detallada de líneas de artículos (*Items: descripción, cantidad, precio unitario, importe*). |
| **`prebuilt-receipt`** | Tickets de compra y recibos | Nombre del comercio, Dirección, Teléfono, Fecha de transacción, Subtotal, Propinas (*Tip*), Total e impuestos. |
| **`prebuilt-idDocument`** | Pasaportes y Carnets | Nombre, Apellidos, Fecha de nacimiento, Fecha de caducidad, Nacionalidad, y lectura estandarizada de la zona MRZ (*Machine Readable Zone*). |
| **`prebuilt-layout`** | Cualquier documento | Extrae la estructura universal: párrafos, títulos, listas, marcas de selección (*selection marks*) y tablas estructuradas completas. |
| **`prebuilt-businessCard`**| Tarjetas de visita | Nombre del contacto, Empresa, Cargo, Correo electrónico, Teléfono y Direcciones web. |

---

### 3.3 Modelos Personalizados (Custom Models)

Cuando los formularios corporativos tienen un diseño específico que no coincide con los modelos precompilados, se debe entrenar un modelo personalizado en **Document Intelligence Studio**:

```
Modelos Personalizados en Document Intelligence
├── 1. Custom Template Model (Modelos basados en Plantilla)
│   ├── Diseñado para formularios con una estructura visual y geométrica estricta y fija.
│   ├── No requiere GPU pesada; mapea campos basándose en coordenadas relativas fijas.
│   └── Requisito crítico de examen: Mínimo 5 documentos de muestra etiquetados.
└── 2. Custom Neural Model (Modelos Neuronales)
    ├── Diseñado para documentos no estructurados o con variaciones geométricas libres (contratos, cartas).
    ├── Utiliza aprendizaje profundo multilingüe para comprender el contexto semántico de los campos.
    └── Requisito: Mínimo 5 documentos de muestra (se recomiendan más para mayor precisión).
```

> [!CRITICAL]
> **Pregunta Invariable de Examen:** Para entrenar cualquier modelo personalizado (*Custom Model*) en Azure AI Document Intelligence, la plataforma exige etiquetar un **mínimo estricto de 5 documentos de muestra**.

---

### 3.4 Modelos Compuestos (Composed Models)
Si una organización procesa diferentes tipos de formularios (ej. Formulario de Alta A-1, Formulario de Baja B-2 y Reclamación C-3), no es necesario que la aplicación cliente identifique previamente qué tipo de documento ha subido el usuario:
- Un **Modelo Compuesto (*Composed Model*)** agrupa hasta **100 modelos personalizados** bajo un único `modelId`.
- Cuando entra un documento, el servicio clasifica automáticamente a qué modelo de la colección corresponde y aplica el extractor correspondiente.

---

### 3.5 Código de Extracción de Facturas con Python

```python
import os
from azure.identity import DefaultAzureCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest

endpoint = os.environ.get("DOCUMENT_INTELLIGENCE_ENDPOINT")
credential = DefaultAzureCredential()

client = DocumentIntelligenceClient(endpoint=endpoint, credential=credential)

# Análisis de factura utilizando el modelo precompilado
with open("factura_proveedor.pdf", "rb") as f:
    poller = client.begin_analyze_document(
        model_id="prebuilt-invoice",
        analyze_request=f.read(),
        content_type="application/pdf"
    )

resultado = poller.result()

for factura in resultado.documents:
    campos = factura.fields
    proveedor = campos.get("VendorName", {}).get("content", "Desconocido")
    total = campos.get("InvoiceTotal", {}).get("content", "0.00")
    print(f"Proveedor: {proveedor} | Total a pagar: {total}")
    
    # Extracción de la tabla de líneas de factura
    if "Items" in campos:
        for item in campos["Items"].get("valueArray", []):
            item_fields = item.get("valueObject", {})
            descripcion = item_fields.get("Description", {}).get("content", "")
            importe = item_fields.get("Amount", {}).get("content", "")
            print(f"  - Concepto: {descripcion} ──> Importe: {importe}")
```

---

## 4. Azure Content Understanding en Microsoft Foundry

### 4.1 La Evolución de la Ingesta Multimodal
**Azure Content Understanding** es la herramienta unificada en Microsoft Foundry diseñada para la nueva generación de aplicaciones generativas y RAG multimodal:
- Unifica el análisis de documentos, imágenes, audio y video en una sola canalización de ingestión.
- **Salidas Optimizadas para RAG:** En lugar de JSONs rígidos de bajo nivel, genera representaciones limpias en **Markdown estructurado** preservando encabezados jerárquicos y tablas, lo que permite que los agentes y LLMs razonen sobre los documentos con máxima fidelidad semántica.

---

### 4.2 Seguridad e IA Responsable en Contenidos Visuales
1. **Detección de Inyección Indirecta en Imágenes:** Mitiga ataques en los que se inserta texto malicioso dentro de capturas de pantalla o documentos escaneados (ej. texto blanco sobre fondo blanco) que busca secuestrar el comportamiento del LLM en flujos RAG multimodales.
2. **Detección de Marcas de Agua (*Watermarks*) y Símbolos Prohibidos:** Comprueba el cumplimiento de políticas de marca y directrices legales corporativas.
3. **Filtros de Contenido Visual:** Bloquea de forma preventiva imágenes que superen los umbrales de severidad en violencia o contenido explícito.

---

### 4.3 Arquitectura del SDK de Azure Content Understanding (`azure-ai-contentunderstanding`)
El SDK moderno unifica la creación y consumo de analizadores:
- **Definición de Esquemas:** Se pasa un JSON (`analyzer_definition`) que especifica campos, tipos de datos (string, array, object) y método de extracción (`generate` o `extract`).
- **Creación Programática:**
  ```python
  poller = client.begin_create_analyzer(
      analyzer_id="mianalizador",
      resource=analyzer_definition,
      allow_replace=True
  )
  resultado = poller.result()
  ```
- **Análisis de Contenido Binario o en Memoria:**
  ```python
  # Para archivos binarios locales:
  poller = client.begin_analyze_binary(
      analyzer_id="mianalizador",
      binary_input=file_bytes
  )
  resultado = poller.result()
  ```

---

## 5. Generación de Contenido Visual y Medios Sintéticos (OpenAI SDK)

### 5.1 Generación de Imágenes (`client.images.generate`)
- **Protocolo:** Consume el endpoint de Azure OpenAI `/openai/v1/`.
- **Formato de Retorno:** Las imágenes generadas suelen devolverse codificadas en Base64 en el campo `b64_json` de la respuesta, requiriendo `base64.b64decode()`.
- **Llamada Típica:**
  ```python
  img = client.images.generate(
      model=model_deployment, # ej. dall-e-3 o gpt-image-2
      prompt="Un robot leyendo un libro en una cafetería futurista",
      n=1
  )
  ```

### 5.2 Generación y Remixing de Vídeo con Sora (`client.videos`)
- **Generación desde Texto:**
  ```python
  video = client.videos.create(
      model=model_deployment, # ej. Sora-2
      prompt="Amanecer sobre un lago de montaña con niebla ascendiendo",
      size="1280x720",
      seconds='4'
  )
  ```
- **Generación Guiada por Imagen de Referencia:** Permite usar una imagen como fotograma clave inicial pasando `input_reference=open("referencia.png", "rb")`.
- **Patrón de Sondeo Asíncrono de Vídeo:**
  El vídeo tarda entre 1 y 5 minutos. Se sondea con `client.videos.retrieve(video_id)` hasta que el estado sea `completed`, `failed` o `cancelled`.
- **Remixing de Vídeo:** Se puede re-estilizar o alterar un vídeo existente llamando a `client.videos.remix(video_id=original_id, prompt="Cambiar paleta de colores a tonos cálidos")`.
- **IA Responsable en Generación de Vídeo:**
  - Prohibición estricta de generar personas reales o figuras públicas.
  - Rechazo de imágenes de entrada que contengan rostros humanos.
  - Rechazo automático de música y personajes con copyright.

---

## 6. Minería de Conocimiento con Azure AI Search

### 6.1 Arquitectura del Pipeline de Ingesta y Enriquecimiento
```
[Origen de Datos] ──> [Descifrado de Documentos] ──> [Skillset con IA] ──> [Mapeo de Campos] ──> [Índice de Búsqueda]
 (Blob Storage)            (Cracking)                 - OCR                  (Field Mappings)    (Search Index)
                                                      - Frases Clave
                                                      - Entidades
```

- **Habilidades Cognitivas (*AI Skills*):**
  - **`OcrSkill`:** Extrae texto impreso y manuscrito de imágenes y PDFs escaneados.
  - **`EntityRecognitionSkill`:** Extrae personas, lugares y organizaciones.
  - **`KeyPhraseExtractionSkill`:** Identifica los puntos clave y conceptos principales.
  - **`ImageAnalysisSkill`:** Genera etiquetas descriptivas y categorías de imágenes.
- **Atributos Clave de los Campos del Índice (Pregunta Clásica de Examen):**
  - `Searchable`: El campo se indexa a texto completo (permite búsquedas léxicas).
  - `Filterable`: Permite usarse en cláusulas `$filter` (ej. `metadata_storage_size lt 380000`).
  - `Sortable`: Permite ordenar resultados (`$orderby`).
  - `Facetable`: Permite agrupar en facetas para navegación por categorías/filtros.
  - `Retrievable`: El contenido del campo puede devolverse en el payload del resultado de búsqueda.
- **Semantic Ranker:** Aplica modelos de comprensión profunda de lenguaje sobre los 50 mejores resultados devueltos por el motor léxico/vectorial para reordenarlos por relevancia semántica y generar respuestas extractivas (*captions/answers*).
- **Consulta con Python SDK (`azure-search-documents`):**
  ```python
  from azure.search.documents import SearchClient
  from azure.core.credentials import AzureKeyCredential

  search_client = SearchClient(search_endpoint, index_name, AzureKeyCredential(query_key))
  resultados = search_client.search(
      search_text="London",
      select=["title", "locations", "persons", "keyPhrases"],
      order_by=["title"],
      include_total_count=True
  )
  ```

---

## 7. Resumen de Puntos Clave y Trampas de Examen

| Escenario de Examen | Trampa Habitual de Microsoft | Solución Oficial Recomendada |
| :--- | :--- | :--- |
| **Búsqueda de Productos por Imagen** | Intentar entrenar miles de clases con Custom Vision. | Usar **Embeddings Multimodales (Florence / Vision 4.0)** y búsqueda por similitud del coseno. |
| **Extracción de Texto en PDFs Densos** | Esperar el texto de vuelta en una llamada síncrona. | Implementar el **patrón asíncrono de la Read API** sondeando la URL de `Operation-Location`. |
| **Digitalización de Facturas y Recibos** | Entrenar un modelo personalizado etiquetando formularios a mano. | Usar los modelos precompilados **`prebuilt-invoice`** o **`prebuilt-receipt`**. |
| **Formulario Corporativo Propietario** | Asumir que se necesitan 1.000 ejemplos para entrenar un modelo personalizado. | Con **5 documentos de muestra etiquetados** se puede entrenar un **Custom Model** en Document Intelligence. |
| **Múltiples Variantes de Formularios** | Escribir lógica condicional en la aplicación cliente para llamar a modelos distintos. | Agrupar los modelos bajo un **Modelo Compuesto (*Composed Model*)** que clasifica y enruta automáticamente. |
| **Esquema Estructurado Multimodal (Audio, Vídeo, Docs)** | Crear servicios separados de Speech, Vision y Language y unirlos a mano. | Usar **Azure Content Understanding** con un analizador y esquema personalizado unificado. |
| **Búsqueda Semántica de Documentos con OCR** | Intentar hacer OCR manual antes de guardar en Azure AI Search. | Usar el **Pipeline de Enriquecimiento con IA (Indexer + Skillset)** de Azure AI Search. |
| **Filtrado vs Búsqueda en AI Search** | Marcar todos los campos como `Searchable` para poder filtrar. | Para filtrar se requiere el atributo **`Filterable`**; `Searchable` es solo para búsqueda de texto completo. |
