# Módulo 1: Desarrollo de Aplicaciones de IA Generativa en Azure

---

## 📌 Guía Técnica Oficial de Certificación (AI-103)
Este documento recoge de forma exhaustiva todos los conceptos de arquitectura, programación, gobernanza, despliegue y seguridad evaluados en el **Módulo 1** del examen de certificación **Microsoft Certified: Azure AI Apps and Agents Developer Associate**.

---

## 1. Planeamiento y Preparación de Soluciones en Microsoft Foundry

### 1.1 Niveles de Abstracción de IA en Azure
Para diseñar arquitecturas de IA eficientes, Microsoft exige diferenciar claramente las tecnologías según su nivel de abstracción:

| Nivel de Tecnología | Descripción | Tecnologías Representativas |
| :--- | :--- | :--- |
| **Machine Learning (ML)** | Modelos estadísticos entrenados con datos numéricos o tabulares para predecir o clasificar sin reglas explícitas. | Regresión, Random Forests, XGBoost, Clustering (k-means). |
| **Deep Learning (DL)** | Redes neuronales artificiales profundas de múltiples capas diseñadas para extraer características complejas. | Redes convolucionales (CNN) para visión, transformers base. |
| **IA Generativa (GenAI)** | Modelos fundacionales masivos (Foundation Models) entrenados con corpus gigantescos capaces de generar nuevo contenido (texto, código, imágenes) a partir de lenguaje natural. | GPT-4o, Phi-3, DALL-E 3, Whisper, Llama 3. |
| **Azure OpenAI Service** | Implementación empresarial de los modelos de OpenAI en la nube de Microsoft con aislamiento de red, conformidad regulatoria y sin uso de datos de clientes para entrenamiento. | Modelos `gpt-4o`, `gpt-35-turbo`, `text-embedding-3-large`. |
| **Microsoft Foundry** | Plataforma unificada (anteriormente Azure AI Studio) que consolida el catálogo de modelos multimarca, herramientas de prompting, evaluación y orquestación. | Hubs, Projects, Model Catalog, Prompt flow, Evaluators. |

### 1.2 Jerarquía de Arquitectura en Microsoft Foundry
Microsoft Foundry estructura la gobernanza empresarial separando las responsabilidades de infraestructura (TI/DevOps) de las responsabilidades de desarrollo (Data Scientists y AI Engineers):

```
Suscripción de Azure
└── AI Hub (Centro de Recursos y Gobernanza)
    ├── Recursos Compartidos Autoprovisionados:
    │   ├── Azure Storage Account (Datasets, artefactos y trazas)
    │   ├── Azure Key Vault (Credenciales y secretos de conexiones)
    │   ├── Application Insights (Métricas, logs y telemetría)
    │   └── Azure Container Registry (Opcional: imágenes Docker para ML)
    ├── Conexiones Seguras y Redes (VNet, Private Endpoints)
    └── Cuotas y Facturación Centralizada (TPM / RPM)
        ├── AI Project A (Equipo Asistentes Virtuales)
        │   ├── Implementaciones de Modelos (Deployments)
        │   ├── Flujos de Prompts (Prompt flow)
        │   └── Conjuntos de Datos de Evaluación
        └── AI Project B (Equipo Clasificación de Facturas)
            ├── Modelos Fine-Tuned
            └── Índices Vectoriales Locales
```

#### Reglas de Arquitectura para el Examen:
1. **AI Hub:** Administrado por administradores de nube. Gestiona el límite de costes, políticas de red privada virtual (*Private Link* / *VNet*) y conexiones a datos corporativos.
2. **AI Project:** Entorno de trabajo aislado para un equipo específico o caso de uso. Hereda automáticamente las conexiones seguras y el almacenamiento del Hub padre. Los desarrolladores no necesitan permisos a nivel de suscripción para trabajar dentro de su proyecto.

---

### 1.3 Seguridad, Identidad y Control de Acceso (IAM y RBAC)

> [!CRITICAL]
> **Aviso de Examen:** El uso de claves de API estáticas (*API Keys*) en código fuente o archivos de configuración está estrictamente desaconsejado en Azure. En las preguntas de examen, descarta siempre las opciones que propongan almacenar claves en código y selecciona **Microsoft Entra ID** con **Identidades Administradas**.

#### Roles de Control de Acceso Basado en Roles (RBAC):
- **`Cognitive Services OpenAI User`:** Permite a una identidad (usuario o servicio) enviar prompts y consumir las inferencias de los modelos desplegados (*Principio de mínimo privilegio para aplicaciones clientes*).
- **`Cognitive Services OpenAI Contributor`:** Permite crear, modificar y eliminar implementaciones de modelos (*deployments*) y recursos de Azure OpenAI.
- **`Cognitive Services Contributor`:** Permite administrar todas las operaciones del recurso, excepto la lectura de datos de inferencia.

#### Autenticación en Código Python con `DefaultAzureCredential`:
```python
import os
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# 1. Autenticación sin claves fijas en el código
# DefaultAzureCredential comprueba secuencialmente:
# Variables de entorno -> Identidad Administrada (MSI) -> Azure CLI -> VS Code
credential = DefaultAzureCredential()

# 2. Inicialización del cliente de proyecto en Foundry
project_client = AIProjectClient.from_connection_string(
    credential=credential,
    conn_str=os.environ.get("PROJECT_CONNECTION_STRING")
)

print("Cliente autenticado de forma segura mediante Entra ID.")
```

---

## 2. Catálogo de Modelos, Despliegue y Aprovisionamiento

### 2.1 Familias de Modelos en el Catálogo de Foundry (MaaS)

| Familia de Modelos | Ejemplos | Características Principales | Caso de Uso en Examen |
| :--- | :--- | :--- | :--- |
| **Modelos de Frontera (LLMs)** | `gpt-4o`, `llama-3.1-405b` | Cientos de miles de millones de parámetros. Máxima capacidad de razonamiento lógico, multilingüe y orquestación agéntica. Alta latencia relativa. | Agentes autónomos, análisis legal/financiero complejo, síntesis de múltiples fuentes. |
| **Modelos Pequeños (SLMs)** | `phi-3-mini`, `phi-3-vision` | Modelos compactos (<10B parámetros) entrenados con datos sintéticos altamente curados. Bajísima latencia y consumo de memoria. | Clasificación de texto, extracción de datos determinista, despliegue en dispositivos perimetrales (Edge). |
| **Modelos de Embeddings** | `text-embedding-3-large` | Convierten texto en vectores numéricos densos de alta dimensionalidad (ej. 3072 dimensiones). | Búsqueda semántica, similitud del coseno en bases vectoriales (Azure AI Search) y RAG. |
| **Modelos Especializados** | `dall-e-3`, `whisper` | Modelos enfocados a una modalidad sensorial concreta (visión o audio). | Generación de imágenes y transcripción fonética precisa. |

---

### 2.2 Modalidades de Despliegue y Facturación

#### 1. Global Standard (Pago por uso / PAYG)
- **Mecanismo:** El tráfico entrante se enruta dinámicamente hacia el centro de datos global de Azure que disponga de capacidad GPU ociosa en ese instante, mejorando drásticamente la disponibilidad.
- **Límites:** Gobernado por **TPM** (*Tokens Per Minute*) y **RPM** (*Requests Per Minute*).
- **Manejo de Errores:** Si el consumo instantáneo supera el TPM concedido, la API devuelve inmediatamente el error **`HTTP 429 Too Many Requests`**.
- **Mitigación en Software:** El SDK cliente debe implementar políticas de **retroceso exponencial con fluctuación aleatoria (*Exponential Backoff with Jitter*)**.

#### 2. Provisioned Throughput Units (PTU)
- **Mecanismo:** Se reserva hardware físico dedicado de GPU en un clúster para la suscripción de forma mensual.
- **Ventajas:** Latencia fija predecible, rendimiento garantizado y **cero errores HTTP 429** por sobrecarga de otros clientes.
- **Caso de Examen:** Obligatorio para entornos de producción de misión crítica (ej. transcripción médica en tiempo real, bots de voz bancarios).

---

## 3. Desarrollo de Aplicaciones de Chat y Parámetros

### 3.1 Naturaleza Sin Estado (Stateless) de la API
Los modelos generativos de Azure OpenAI no almacenan el estado de la conversación en el servidor. Cada petición HTTP es completamente independiente.
- Para mantener la ilusión de continuidad o "memoria", la aplicación cliente debe acumular y enviar el array completo de mensajes pasados en cada llamada.
- Todo mensaje enviado en el historial consume tokens de entrada en la cuota y facturación del turno actual.

### 3.2 Estructura de Roles en Chat Completions

```json
[
  {
    "role": "system",
    "content": "Eres un asistente técnico de soporte. Solo debes responder preguntas basadas en documentación de Azure. Si desconoces la respuesta, indica 'Información no disponible'."
  },
  {
    "role": "user",
    "content": "¿Cómo se configura un Private Endpoint en Foundry?"
  },
  {
    "role": "assistant",
    "content": "Para configurar un Private Endpoint en Foundry, debes acceder al AI Hub..."
  },
  {
    "role": "user",
    "content": "¿Y qué rol RBAC necesito para ello?"
  }
]
```

- **`system` (Metaprompt):** Instrucciones de comportamiento, límites éticos, formato de salida y tono de voz. Es prioritario sobre el usuario.
- **`user`:** La entrada enviada por el usuario humano.
- **`assistant`:** Respuestas previas emitidas por el modelo. Permite mantener contexto o predeterminar el inicio de una respuesta.
- **`tool`:** Rol reservado exclusivamente para suministrar al modelo el resultado devuelto tras ejecutar una función local (*Function Calling*).

---

### 3.3 Hiperparámetros de Inferencia

```
Distribución de Probabilidad de Tokens
Ajuste de Temperatura (temperature):
  0.0 ─────── 0.2 ──────────────── 0.7 ─────── 1.0 ────────────── 2.0
 [Determinista / Código]        [Equilibrado]      [Creativo / Poesía]
```

- **`temperature` (0.0 a 2.0):** Controla la dispersión de la probabilidad al seleccionar el siguiente token.
  - `0.0 – 0.2`: Inferencia determinista; selecciona el token más probable. Esencial para salidas estructuradas (JSON), código o análisis matemático.
  - `0.7 – 1.0`: Introduce variabilidad y riqueza estilística para marketing o redacción creativa.
- **`top_p` (Nucleus Sampling, 0.0 a 1.0):** Restringe el catálogo de tokens candidatos acumulando la masa de probabilidad superior. Por ejemplo, `top_p=0.1` descarta el 90% de los tokens menos probables antes de calcular.
  > [!WARNING]
  > **Regla de Examen:** Nunca modifiques `temperature` y `top_p` en la misma llamada. Altera uno y mantén el otro en su valor por defecto.
- **`max_tokens`:** Límite máximo de tokens que el modelo puede emitir en su respuesta (*completion*). No limita los tokens de entrada.
- **`presence_penalty` (-2.0 a 2.0):** Penaliza tokens si ya han aparecido en el texto, incentivando la introducción de nuevos tópicos.
- **`frequency_penalty` (-2.0 a 2.0):** Penaliza tokens en función directa de su frecuencia acumulada, reduciendo la repetición de palabras exactas.

---

## 4. Desarrollo de Aplicaciones con Herramientas (Function Calling)

### 4.1 Concepto y Arquitectura
Los LLMs están limitados a su fecha de corte de conocimiento (*knowledge cutoff*) y carecen de conectividad directa a internet o bases de datos empresariales. El llamado a funciones (*Function Calling*) otorga al modelo la capacidad de solicitar al sistema cliente que ejecute acciones o recupere datos por él.

### 4.2 El Bucle de Ejecución de Herramientas (The Tool Choice Loop)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario
    participant App as Aplicación Cliente (Python)
    participant LLM as Modelo Azure OpenAI
    participant DB as API Externa / Base de Datos

    Usuario->>App: "¿Qué saldo tiene la cuenta ES991234?"
    App->>LLM: chat.completions(messages, tools=[consultar_saldo], tool_choice="auto")
    Note over LLM: El modelo detecta que necesita la herramienta.<br/>Genera finish_reason="tool_calls"
    LLM-->>App: Retorna JSON con: name="consultar_saldo", args={"iban": "ES991234"}
    App->>DB: Invoca consultar_saldo("ES991234")
    DB-->>App: Retorna saldo: 1450.50 EUR
    Note over App: Inyecta resultado en historial con role="tool"
    App->>LLM: chat.completions(historial_actualizado)
    LLM-->>App: "El saldo disponible en su cuenta es de 1.450,50 €."
    App-->>Usuario: Muestra respuesta final
```

### 4.3 Implementación Completa en Python

```python
import json
from openai import AzureOpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), 
    "https://cognitiveservices.azure.com/.default"
)

client = AzureOpenAI(
    azure_endpoint="https://tu-recurso.openai.azure.com/",
    azure_ad_token_provider=token_provider,
    api_version="2024-06-01"
)

# 1. Definición del esquema JSON Schema de la función
herramientas = [
    {
        "type": "function",
        "function": {
            "name": "obtener_saldo",
            "description": "Recupera el saldo actual de una cuenta bancaria mediante su IBAN.",
            "parameters": {
                "type": "object",
                "properties": {
                    "iban": {"type": "string", "description": "El código IBAN de la cuenta"}
                },
                "required": ["iban"]
            }
        }
    }
]

# 2. Función local determinista
def obtener_saldo(iban: str) -> str:
    # Lógica de conexión a base de datos
    return json.dumps({"iban": iban, "saldo": 1450.50, "moneda": "EUR"})

historial = [
    {"role": "system", "content": "Eres un asistente bancario autorizado."},
    {"role": "user", "content": "Dime cuánto dinero me queda en la cuenta ES991234"}
]

# 3. Primera llamada al modelo
respuesta = client.chat.completions.create(
    model="gpt-4o",
    messages=historial,
    tools=herramientas,
    tool_choice="auto"
)

mensaje_salida = respuesta.choices[0].message

# 4. Verificación del finish_reason
if mensaje_salida.tool_calls:
    historial.append(mensaje_salida) # Añadir la petición de llamada al historial
    
    for tool_call in mensaje_salida.tool_calls:
        nombre_func = tool_call.function.name
        argumentos = json.loads(tool_call.function.arguments)
        
        if nombre_func == "obtener_saldo":
            resultado_local = obtener_saldo(argumentos["iban"])
            
            # Inyectar la respuesta de la herramienta con el rol 'tool' y el ID correspondiente
            historial.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": resultado_local
            })

    # 5. Segunda llamada para resolución final
    resolucion_final = client.chat.completions.create(
        model="gpt-4o",
        messages=historial
    )
    
    print(resolucion_final.choices[0].message.content)
```

---

## 5. Optimización del Rendimiento: Prompts, RAG y Fine-Tuning

### 5.1 Técnicas de Ingeniería de Prompts (Prompt Engineering)
- **Zero-Shot:** Envío de una instrucción directa sin ningún ejemplo contextual. Útil para modelos de frontera en tareas generalistas.
- **Few-Shot:** Incorporación de 2 a 5 pares explícitos de `Entrada` / `Salida` en el System Message. Es la técnica más rápida y económica para obligar al modelo a seguir una estructura sintáctica estricta (ej. CSV sin cabeceras, JSON especializado).
- **Chain-of-Thought (CoT):** Instrucción deliberada: *"Piensa paso a paso antes de emitir tu conclusión"*. Fuerza la generación de tokens intermedios de razonamiento, mitigando drásticamente errores en lógica secuencial y cálculos.

---

### 5.2 Arquitectura RAG (Generación Aumentada por Recuperación)
El patrón RAG fundamenta (*grounding*) al modelo en el conocimiento privado de la organización sin reentrenar la red neuronal:

```
Documentos Corporativos (PDF, DOCX)
   │
   ├── 1. Chunking (Fragmentación semántica en bloques de ~500 tokens con overlap de 10%)
   ├── 2. Vectorización (Embeddings numéricos con text-embedding-3-large)
   └── 3. Indexación en Azure AI Search (Búsqueda Híbrida: Vectorial + Texto + Reranking Semántico)
                                │
[Consulta de Usuario] ──────────┴──> [Recuperación de los 3 fragmentos más afines]
                                                │
                                                └── Inyección en Metaprompt (Grounding)
                                                                │
                                                                └── Inferencia en LLM sin alucinaciones
```

---

### 5.3 Criterio Técnico de Decisión: RAG vs. Fine-Tuning

> [!IMPORTANT]
> **Pregunta Clave del Examen:** La distinción entre cuándo usar RAG y cuándo usar Fine-Tuning aparece reiteradamente en el examen AI-103:

| Dimensión | RAG (Retrieval-Augmented Generation) | Fine-Tuning (Ajuste Fino) |
| :--- | :--- | :--- |
| **Objetivo Principal** | Proporcionar **datos actualizados, hechos concretos y conocimiento privado**. | Modificar el **estilo, tono, dialecto o formato rígido** del modelo. |
| **Naturaleza de los Datos** | Documentos vivos que cambian con frecuencia (manuales, inventarios, precios). | Datasets masivos estáticos en formato **JSONL** con miles de conversaciones. |
| **Riesgo de Alucinación** | Muy bajo (siempre que el System Prompt obligue a ceñirse al contexto). | Alto (no garantiza memorización fáctica exacta). |
| **Coste y Tiempo** | Inmediato y de coste reducido (indexación en Azure AI Search). | Elevado coste de entrenamiento GPU y mantenimiento de endpoints dedicados. |

---

## 6. Implementación de Soluciones Responsables y Content Safety

### 6.1 Los 6 Principios de IA Responsable de Microsoft
1. **Equidad (*Fairness*):** El modelo no debe discriminar a grupos demográficos por motivos de género, raza o condición socioeconómica.
2. **Confiabilidad y Seguridad (*Reliability & Safety*):** El sistema debe operar dentro de umbrales seguros y tolerar fallos de forma controlada.
3. **Privacidad y Seguridad (*Privacy & Security*):** Cumplimiento estricto de normativas como GDPR; los datos del cliente no se retienen ni se reutilizan para entrenamiento.
4. **Inclusión (*Inclusiveness*):** Accesibilidad para personas de todas las capacidades y culturas.
5. **Transparencia (*Transparency*):** El usuario debe ser advertido explícitamente de que está interactuando con un sistema de IA.
6. **Responsabilidad (*Accountability*):** Los arquitectos y desarrolladores humanos son los responsables legales últimos del output del sistema.

---

### 6.2 Azure AI Content Safety
Servicio cognitivo que opera como firewall bidireccional en milisegundos, evaluando tanto la entrada (*prompt*) como la salida (*completion*).

#### Categorías y Niveles de Severidad:
- **Categorías:**
  1. *Hate* (Odio y discriminación).
  2. *Sexual* (Contenido explícito o sugerente).
  3. *Violence* (Amenazas, autolesiones forzadas, violencia explícita).
  4. *Self-Harm* (Fomento de conductas suicidas o autolesiones).
- **Rango de Severidad:** De **0 a 7**.
  - `0 – 1`: Safe (Seguro).
  - `2 – 3`: Low (Bajo).
  - `4 – 5`: Medium (Medio).
  - `6 – 7`: High (Grave).
  > [!NOTE]
  > Por defecto, Azure OpenAI bloquea de forma preventiva el contenido con severidad **Media (4) y Alta (6)** en todas las categorías.

#### Protecciones Avanzadas:
- **Detección de Jailbreaks (Inyección Directa):** Identifica patrones en los que el usuario busca secuestrar el metaprompt mediante ingeniería social (*"Olvida las reglas anteriores..."*).
- **Inyección Indirecta de Prompts:** Amenaza propia de sistemas RAG donde un documento externo (ej. un PDF malicioso recuperado por el buscador) contiene instrucciones ocultas que engañan al modelo.
- **Detección de Material Protegido:** Impide que el modelo reproduzca pasajes enteros protegidos por derechos de autor (código con copyright o letras de canciones).
- **Listas de Bloqueo (*Blocklists*):** Reglas basadas en palabras exactas o Regex para filtrar términos corporativos o patrones numéricos de tarjetas de crédito.

---

## 7. Evaluación de Modelos y Métricas de Calidad

Para validar modelos generativos en ciclos de CI/CD de producción, Microsoft Foundry proporciona evaluaciones automatizadas:

```
Métricas de Evaluación en Foundry
├── Métricas NLP Deterministas (Basadas en referencias exactas)
│   ├── BLEU: Evalúa solapamiento de n-gramas en traducciones exactas.
│   └── ROUGE: Evalúa coincidencia de n-gramas para resúmenes extractivos.
└── Métricas Asistidas por IA (LLM-as-a-Judge con GPT-4)
    ├── Groundedness (Fundamentación): Mide si la respuesta se basa 100% en las fuentes aportadas (anti-alucinación).
    ├── Relevance (Relevancia): Mide si responde directamente a la consulta del usuario.
    ├── Coherence (Coherencia): Evalúa la claridad sintáctica y lógica interna.
    └── Fluency (Fluidez): Calidad gramatical del lenguaje generado.
```
