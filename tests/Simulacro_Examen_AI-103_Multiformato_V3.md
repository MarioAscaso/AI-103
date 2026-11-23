# Simulacro de Examen Oficial AI-103: Multiformato Avanzado (Volumen 3)
**Certificación**: Microsoft Certified: Azure AI Apps and Agents Developer Associate (AI-103)
**Nivel**: Nivel Ultra-Riguroso (Distractores Altamente Plausibles y Criterios Arquitectónicos Finos)
**Total de Preguntas**: 50 | **Tiempo Límite**: 120 minutos | **Puntuación de Corte**: 700 / 1000 puntos

---
## Distribución y Tipología de Preguntas

| Formato de Pregunta | Cantidad | Descripción operativa en la prueba |
| :--- | :---: | :--- |
| **Selección Única Compleja** | 19 | Opciones 100% verosímiles técnicamente, diferenciadas por matices exactos de gobernanza, RBAC o redes. |
| **Completar Código con Desplegables** | 16 | Fragmentos de Python SDK / Bicep reales con 2 a 3 cuadros interactivos a seleccionar. |
| **Selección Múltiple (2 o 3 respuestas)** | 15 | Casos de diseño donde se deben seleccionar exactamente 2 o 3 componentes requeridos. |
| **Total** | **50** | **Cobertura exhaustiva de los 5 dominios oficiales** |


---

# Dominio 1: Planificar y gestionar soluciones de Azure AI

### Pregunta 1 [Selección Única Compleja]

Una organización sanitaria despliega Microsoft Foundry y requiere que las aplicaciones cliente utilicen una identidad administrada asignada por el usuario (User-Assigned Managed Identity) para interactuar con un recurso de Azure OpenAI situado en un grupo de recursos compartido. El equipo de seguridad exige aplicar el principio de mínimo privilegio estricto para permitir únicamente el envío de prompts y recepción de respuestas de modelos ya desplegados, impidiendo tajantemente la creación de nuevos despliegues o la modificación de cuotas. ¿Cuál es el rol RBAC exacto que debe asignarse a la identidad administrada en el ámbito del recurso de Azure OpenAI?

- **A)** Cognitive Services OpenAI Contributor
- **B)** Cognitive Services User
- **C)** Azure AI Developer
- **D)** Cognitive Services OpenAI User

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: D**

**Justificación Técnica Oficial:**
`Cognitive Services OpenAI User` es el rol RBAC de mínimo privilegio diseñado específicamente para el plano de datos de Azure OpenAI. Otorga exclusivamente permisos para generar inferencias (chat completions, embeddings) consumiendo los modelos existentes, sin facultades para crear, escalar, reconfigurar o eliminar despliegues de modelos.

**Análisis de Trampas en los Distractores:**
`Cognitive Services OpenAI Contributor` otorga permisos completos en el plano de control y datos de Azure OpenAI, incluyendo la creación y eliminación de despliegues y trabajos de fine-tuning, violando el mínimo privilegio. `Cognitive Services User` otorga permisos de lectura de datos sobre servicios cognitivos tradicionales (como Vision o Language), pero no incluye las acciones específicas requeridas para inferencia sobre Azure OpenAI. `Azure AI Developer` es un rol orientado a proyectos y centros de AI Foundry que abarca capacidades más amplias de experimentación y cómputo, excediendo el ámbito de inferencia restringida solicitado.

</details>

---

### Pregunta 2 [Completar Código con Cuadros Desplegables]

Se define una plantilla de Bicep para desplegar un recurso de Azure AI Services con directiva de red estricta. La normativa corporativa exige que el recurso rechace de forma predeterminada todo el tráfico procedente de internet pública, habilite subdominio personalizado obligatorio para autenticación Entra ID, y solo admita tráfico enrutado mediante Private Endpoints. Completa los huecos de la definición de infraestructura.

```bicep
resource aiAccount 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
  name: 'ais-clinica-corp'
  location: 'westeurope'
  kind: 'AIServices'
  sku: { name: 'S0' }
  properties: {
    customSubDomainName: 'ais-clinica-corp'
    publicNetworkAccess: [ Cuadro 1 ]
    networkAcls: {
      defaultAction: [ Cuadro 2 ]
      virtualNetworkRules: []
      ipRules: []
    }
  }
}
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `'Enabled'` • `'SecuredByPerimeter'` • `'Restricted'` • `'Disabled'` |
| **Cuadro 2** | `'Allow'` • `'Deny'` • `'Block'` • `'Drop'` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `'Disabled'`
- **Cuadro 2**: `'Deny'`

**Justificación Técnica Oficial:**
1) En Azure Resource Manager / Bicep, la propiedad `publicNetworkAccess` en recursos de Cognitive Services acepta formalmente `'Disabled'` para bloquear de forma absoluta las conexiones procedentes de direcciones IP públicas de internet. 2) En el bloque `networkAcls`, la acción predeterminada para el tráfico no enlazado a reglas explícitas de red virtual es `'Deny'`.

**Desglose de Opciones Incorrectas:**
`'SecuredByPerimeter'` y `'Restricted'` no son literales válidos en el esquema ARM de `Microsoft.CognitiveServices/accounts`. `'Block'` y `'Drop'` son términos de cortafuegos de red, pero la especificación declarativa de Azure Network ACLs utiliza exclusivamente `'Deny'` o `'Allow'`.

</details>

---

### Pregunta 3 [Selección Múltiple (Elegir 2 respuestas)]

Un arquitecto configura la resiliencia y recuperación ante desastres para un clúster de inferencia de Azure OpenAI que procesa transacciones críticas en tiempo real. Se requiere que si la región primaria (North Europe) sufre una interrupción total, las peticiones se desvíen automáticamente a la región secundaria (East US) sin que las aplicaciones cliente tengan que modificar sus endpoints ni gestionar tokens de acceso independientes por región. ¿Cuáles DOS componentes arquitectónicos de Azure deben implementarse? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Desplegar Azure API Management (APIM) configurado con una directiva de backend pool con sondeo de estado de salud (health check) y conmutación automática por error.
- [ ] **B)** Configurar Azure Front Door con reglas de enrutamiento basadas en DNS dinámico sin capa intermedia de API Management.
- [ ] **C)** Configurar una identidad administrada asignada por el sistema en APIM y otorgarle el rol 'Cognitive Services OpenAI User' sobre los recursos de Azure OpenAI en ambas regiones.
- [ ] **D)** Crear una suscripción de eventos en Azure Event Grid que ejecute una Azure Function para reiniciar el recurso caído.
- [ ] **E)** Configurar una clave simétrica compartida idéntica en los archivos appsettings.json de las aplicaciones cliente.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: A, C**

**Justificación Técnica Oficial:**
El patrón de diseño canónico de Microsoft para conmutación transparente multirregión en Azure OpenAI consiste en: 1) Utilizar Azure API Management (APIM) como punto de entrada unificado, implementando un `backend-pool` con comprobaciones de estado periódicas que desvíe el tráfico a la región secundaria ante fallos HTTP 5xx o desconexiones. 2) Otorgar a la Managed Identity de APIM el rol `Cognitive Services OpenAI User` en ambas instancias de Azure OpenAI, permitiendo que APIM autentique contra ambos backends sin depender de claves de API estáticas.

**Análisis de Trampas en los Distractores:**
Azure Front Door por sí solo enruta tráfico HTTP/HTTPS a nivel global, pero no gestiona la inyección transparente de tokens Entra ID de Cognitive Services ni las políticas avanzadas de control de cuotas y retry de tokens de Azure OpenAI. Event Grid no ofrece enrutamiento síncrono de peticiones en tiempo real para llamadas de inferencia de baja latencia. Las claves de API en Azure OpenAI son independientes por recurso y región; no es posible forzar claves simétricas compartidas idénticas entre diferentes cuentas PaaS.

</details>

---

### Pregunta 4 [Completar Código con Cuadros Desplegables]

Una aplicación de analítica corporativa consulta Azure Monitor para extraer los registros de auditoría de inferencia de Azure OpenAI almacenados en Log Analytics. El objetivo es identificar qué usuarios o aplicaciones están consumiendo el mayor número de tokens totales (prompt + completion) en las últimas 24 horas. Completa los huecos de la consulta KQL (Kusto Query Language).

```kusto
[ Cuadro 1 ]
| where TimeGenerated >= ago(24h)
| where OperationName == 'ChatCompletion_Create' or OperationName == 'Completion_Create'
| extend TotalTokens = toint(properties_s.[ Cuadro 2 ])
| summarize ConsumoTotal = sum(TotalTokens) by [ Cuadro 3 ]
| order by ConsumoTotal desc
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `AppTraces` • `AzureDiagnostics` • `AzureMetrics` • `CognitiveServicesAudit` |
| **Cuadro 2** | `total_tokens` • `token_count` • `billing_tokens` • `usage.total_tokens` |
| **Cuadro 3** | `CallerIPAddress` • `identity_s` • `ResourceGroup` • `SubscriptionId` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `AzureDiagnostics`
- **Cuadro 2**: `usage.total_tokens`
- **Cuadro 3**: `identity_s`

**Justificación Técnica Oficial:**
1) Cuando se configuran Diagnostic Settings en recursos PaaS de Cognitive Services en modo Azure Diagnostics, los registros se canalizan a la tabla estándar `AzureDiagnostics`. 2) En el payload JSON de la categoría `RequestResponse`, los tokens consumidos se reportan en la propiedad `properties_s.usage.total_tokens`. 3) El campo que identifica al llamador autenticado por Entra ID en los registros de diagnóstico es `identity_s`.

**Desglose de Opciones Incorrectas:**
`AppTraces` corresponde a registros de Application Insights emitidos por código personalizado, no a los logs nativos de Azure Diagnostics del servicio. `AzureMetrics` contiene agregados numéricos temporales precomputados, no el detalle fila a fila de cada llamada de inferencia. `CallerIPAddress` agrupa por dirección IP de red, lo que en entornos con proxies o NAT compartidas no distingue entre identidades de usuario.

</details>

---

### Pregunta 5 [Selección Única Compleja]

Una empresa financiera utiliza Microsoft Foundry conectado a un Azure Storage Account que almacena datos de entrenamiento sensibles. Se implementa una Managed VNet en el AI Hub en modo 'AllowOnlyApprovedOutbound'. Sin embargo, los trabajos de entrenamiento fallan con un error de acceso denegado al intentar leer el Blob Storage. Al revisar la cuenta de almacenamiento, se confirma que el cortafuegos está habilitado con 'Selected networks'. ¿Cuál es el motivo exacto del fallo y cómo debe resolverse sin exponer el almacenamiento a internet pública?

- **A)** Se debe agregar la dirección IP pública del desarrollador en la lista de excepciones de red del Storage Account.
- **B)** Se debe crear una regla de salida de tipo Managed Private Endpoint en el AI Hub hacia el recurso de Storage (subrecurso 'blob') y aprobar la solicitud de conexión privada en el portal de Storage.
- **C)** Se debe cambiar la directiva del cortafuegos de la cuenta de almacenamiento a 'Allow trusted Microsoft services to access this storage account'.
- **D)** Se debe habilitar el protocolo NFS v3 en la cuenta de almacenamiento y conectar el Hub mediante túnel SMB.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: B**

**Justificación Técnica Oficial:**
En una Managed VNet de Foundry configurada con aislamiento saliente estricto (`AllowOnlyApprovedOutbound`), los cómputos de entrenamiento residen en una red aislada administrada por Microsoft. Para que alcancen una cuenta de almacenamiento protegida con cortafuegos, es obligatorio establecer un 'Managed Private Endpoint' desde el AI Hub hacia el subrecurso `blob` del Storage Account y aprobar la conexión privada pendiente.

**Análisis de Trampas en los Distractores:**
Agregar la IP pública del desarrollador solo permite el acceso a la máquina personal de ese individuo, pero no a los clústeres de cómputo del AI Hub en la nube. La excepción de servicios de confianza de Microsoft aplica a servicios multinquilino globales específicos, pero los cómputos gestionados de Foundry en VNet administrada requieren expresamente puntos de conexión privados. Habilitar NFS v3 no resuelve el enrutamiento de red privada y añade requerimientos de red incompatibles con los datasets estándar de Foundry.

</details>

---

### Pregunta 6 [Selección Múltiple (Elegir 2 respuestas)]

Se requiere aplicar gobernanza automática sobre todos los recursos de Azure AI desplegados en una suscripción corporativa mediante Azure Policy. El objetivo es impedir el aprovisionamiento de cualquier recurso que admita autenticación local mediante claves API estáticas o que tenga deshabilitado el cifrado por claves administradas por el cliente (CMK). ¿Cuáles DOS efectos de Azure Policy deben asignarse para auditar recursos existentes que no cumplan y bloquear el despliegue de nuevos recursos no conformes? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Asignar una directiva con efecto 'Disabled' para que la validación se ejecute exclusivamente en servidores locales on-premises.
- [ ] **B)** Asignar una iniciativa de directivas con efecto 'Deny' en el ámbito de la suscripción para rechazar en tiempo de despliegue peticiones ARM no conformes.
- [ ] **C)** Asignar una directiva con efecto 'Append' para insertar claves de cifrado en texto plano dentro del payload de despliegue.
- [ ] **D)** Asignar directivas con efecto 'Audit' (o 'AuditIfNotExists') para identificar y generar informes de cumplimiento sobre recursos ya creados sin interrumpir su operación.
- [ ] **E)** Configurar una alerta de Azure Advisor para eliminar automáticamente los grupos de recursos no conformes cada 5 minutos.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: B, D**

**Justificación Técnica Oficial:**
En el ciclo de gobernanza con Azure Policy: 1) El efecto `'Deny'` evalúa la petición en Azure Resource Manager antes de que se cree el recurso y la rechaza inmediatamente si no cumple los requisitos (ej. si `disableLocalAuth` no es true o si falta CMK). 2) El efecto `'Audit'` permite detectar qué recursos previamente desplegados incumplen la norma y los marca en el panel de cumplimiento sin causar disrupciones en entornos productivos.

**Análisis de Trampas en los Distractores:**
El efecto `'Disabled'` desactiva por completo la evaluación de la directiva, impidiendo tanto la auditoría como el bloqueo. El efecto `'Append'` añade campos a la petición ARM durante la creación, pero no debe usarse para inyectar claves en texto plano. Azure Advisor es un servicio de recomendaciones de optimización y no dispone de automatismos para eliminar grupos de recursos en intervalos de 5 minutos.

</details>

---

### Pregunta 7 [Completar Código con Cuadros Desplegables]

Un desarrollador configura un script en Python utilizando la librería `azure-ai-projects` para autenticar contra un AI Hub en Microsoft Foundry utilizando una identidad administrada asignada por el sistema en una máquina virtual de Azure. Completa los huecos para configurar el cliente e invocar la conexión hacia el servicio de inferencia asociado.

```python
from azure.identity import [ Cuadro 1 ]
from azure.ai.projects import [ Cuadro 2 ]

# Autenticacion sin claves basada en la identidad del sistema de la VM
credential = [ Cuadro 1 ]()

project_client = [ Cuadro 2 ].from_connection_string(
    conn_str=project_connection_string,
    credential=credential
)

# Recuperar cliente de inferencia de chat preconfigurado en el proyecto
chat_client = project_client.[ Cuadro 3 ].get_chat_completions_client()
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `InteractiveBrowserCredential` • `CertificateCredential` • `DefaultAzureCredential` • `UsernamePasswordCredential` |
| **Cuadro 2** | `AIProjectClient` • `FoundryWorkspaceClient` • `AzureAIManagerClient` • `CognitiveProjectClient` |
| **Cuadro 3** | `chat` • `models` • `inference` • `deployments` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `DefaultAzureCredential`
- **Cuadro 2**: `AIProjectClient`
- **Cuadro 3**: `inference`

**Justificación Técnica Oficial:**
En el SDK `azure-ai-projects`: 1) `DefaultAzureCredential` resuelve automáticamente la identidad administrada en entornos de Azure sin requerir configuración manual. 2) La clase principal para conectar con proyectos de Foundry es `AIProjectClient`. 3) El submódulo que expone los clientes de inferencia de modelos en el proyecto es `project_client.inference`.

**Desglose de Opciones Incorrectas:**
`InteractiveBrowserCredential` requiere intervención humana en una ventana de navegador web, lo cual falla en servicios de fondo o VMs sin interfaz gráfica. `FoundryWorkspaceClient` no existe en el SDK oficial. `chat` o `models` no son submódulos directos de fábrica en `AIProjectClient` para obtener `ChatCompletionsClient`.

</details>

---

### Pregunta 8 [Selección Única Compleja]

Una empresa multinacional que opera bajo el marco regulatorio europeo (GDPR) implementa modelos de lenguaje en Azure OpenAI. Se requiere garantizar que ningún dato de prompts o completions generado por los usuarios salga físicamente de las fronteras geográficas de la Unión Europea, incluso durante picos de demanda imprevistos. ¿Qué tipo de despliegue de modelo debe seleccionarse en Microsoft Foundry para satisfacer este requisito?

- **A)** Despliegue de tipo 'Data Zone Standard' configurado explícitamente en la zona de datos 'EU'.
- **B)** Despliegue de tipo 'Global Standard' para maximizar el throughput sin restricciones de enrutamiento.
- **C)** Despliegue de tipo 'Global Batch' con retención de 90 días en la región Este de EE. UU.
- **D)** Despliegue de tipo 'Provisioned Managed' desactivando el cifrado en tránsito.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: A**

**Justificación Técnica Oficial:**
La modalidad 'Data Zone Standard' en Azure OpenAI permite aprovechar la infraestructura elástica multirregión de Microsoft garantizando contractualmente que el procesamiento y almacenamiento de los datos de inferencia permanecen estrictamente confinados dentro de los límites de la geografía designada (en este caso, la Unión Europea), dando pleno cumplimiento a GDPR.

**Análisis de Trampas en los Distractores:**
Global Standard enruta dinámicamente las peticiones a centros de datos de cualquier región del mundo con capacidad disponible (incluyendo EE. UU.), violando el confinamiento geográfico estricto de GDPR. Global Batch envía las cargas de trabajo de inferencia diferida a cualquier infraestructura disponible a nivel global. Desactivar el cifrado en tránsito es una vulneración crítica de seguridad y no resuelve la soberanía de los datos.

</details>

---

### Pregunta 9 [Selección Múltiple (Elegir 3 respuestas)]

Se requiere desplegar una instancia de Azure Key Vault dedicada a custodiar las claves de cifrado administradas por el cliente (CMK) para los servicios cognitivos de una empresa. ¿Cuáles TRES opciones de configuración deben establecerse obligatoriamente en el Key Vault para que Azure AI Services pueda asociar la clave de cifrado sin errores de validación de directiva? (Selecciona TRES opciones).

> **Instrucción**: Selecciona exactamente **3** respuestas correctas.

- [ ] **A)** Habilitar la propiedad 'Soft Delete' en el almacén de claves.
- [ ] **B)** Habilitar la propiedad 'Purge Protection' en el almacén de claves.
- [ ] **C)** Generar una clave de tipo RSA con una longitud mínima de 2048 bits (o 3072/4096 bits).
- [ ] **D)** Configurar la clave como una clave de tipo 'EC' (Curva Elíptica) de 256 bits.
- [ ] **E)** Deshabilitar Azure RBAC y utilizar exclusivamente claves asimétricas exportables con clave privada descargable.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: A, B, C**

**Justificación Técnica Oficial:**
Para integrar CMK con Azure Cognitive Services / Foundry: 1) `Soft Delete` debe estar habilitado para evitar borrado accidental inmediato. 2) `Purge Protection` es un requisito estricto para garantizar que nadie pueda forzar la destrucción permanente de la clave durante el periodo de retención. 3) El algoritmo criptográfico soportado para CMK en los servicios de Azure AI es obligatoriamente RSA con una longitud mínima de 2048 bits.

**Análisis de Trampas en los Distractores:**
Las claves de curva elíptica (EC) no están soportadas para el cifrado de datos en reposo (CMK envelope encryption) en Azure AI Services. Las claves utilizadas para CMK deben ser no exportables (las operaciones criptográficas se ejecutan dentro del HSM/módulo de Key Vault) y Azure RBAC es el modelo recomendado por Microsoft.

</details>

---

### Pregunta 10 [Selección Única Compleja]

Un desarrollador automatiza la creación de un AI Hub en Microsoft Foundry utilizando la CLI de Azure (`az`). El comando falla indicando que faltan proveedores de recursos obligatorios no registrados en la suscripción de Azure. ¿Cuál de los siguientes proveedores de recursos es estrictamente obligatorio para las operaciones de Microsoft Foundry y Azure AI?

- **A)** Microsoft.ClassicCompute y Microsoft.DataFactory
- **B)** Microsoft.Automation y Microsoft.BatchAI
- **C)** Microsoft.CognitiveServices y Microsoft.MachineLearningServices
- **D)** Microsoft.DevCenter y Microsoft.ContainerService

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: C**

**Justificación Técnica Oficial:**
Microsoft Foundry y sus AI Hubs/Projects se sustentan sobre la infraestructura de `Microsoft.MachineLearningServices` (que proporciona el plano de control de hubs, workspaces, cómputos y conexiones) y `Microsoft.CognitiveServices` (que provee los modelos fundacionales de Azure OpenAI y servicios cognitivos asociados). Ambos proveedores deben estar registrados (`Registered`).

**Análisis de Trampas en los Distractores:**
`Microsoft.ClassicCompute` es la infraestructura obsoleta ASM de Azure y `DataFactory` es un servicio de integración de datos ETL. `BatchAI` fue un servicio previo retirado hace años, sustituido por Azure Machine Learning. `DevCenter` corresponde a entornos de desarrollo de estaciones de trabajo para programadores, no al plano de control de AI Foundry.

</details>

---


---

# Dominio 2: Implementar soluciones de IA generativa con Microsoft Foundry

### Pregunta 11 [Completar Código con Cuadros Desplegables]

Un desarrollador utiliza el SDK oficial `azure-ai-inference` en Python para invocar un modelo de embeddings (como `text-embedding-3-large`) desplegado en Microsoft Foundry, con el fin de vectorizar un lote de preguntas de clientes. Completa los huecos para configurar el cliente de embeddings y generar los vectores.

```python
from azure.ai.inference import [ Cuadro 1 ]
from azure.core.credentials import AzureKeyCredential

client = [ Cuadro 1 ](
    endpoint='https://mi-embeddings.services.ai.azure.com',
    credential=AzureKeyCredential('MI_API_KEY')
)

response = client.[ Cuadro 2 ](
    input=['¿Cómo cancelo mi suscripción?', '¿Cuál es el horario de atención?'],
    model='text-embedding-3-large'
)

for item in response.data:
    vector = item.[ Cuadro 3 ]
    print(f'Dimensión del vector: {len(vector)}')
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `VectorInferenceClient` • `TextEmbeddingClient` • `EmbeddingsClient` • `AzureEmbeddingModel` |
| **Cuadro 2** | `embed` • `create` • `vectorize` • `compute_embeddings` |
| **Cuadro 3** | `vector` • `values` • `embedding` • `dense_array` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `EmbeddingsClient`
- **Cuadro 2**: `embed`
- **Cuadro 3**: `embedding`

**Justificación Técnica Oficial:**
En el SDK `azure-ai-inference`: 1) La clase dedicada para generación de vectores densos es `EmbeddingsClient`. 2) El método para computar embeddings a partir de una lista de cadenas de texto es `embed()`. 3) Cada elemento devuelto en `response.data` expone la lista de valores de punto flotante en la propiedad `embedding`.

**Desglose de Opciones Incorrectas:**
`VectorInferenceClient` y `TextEmbeddingClient` no existen en `azure.ai.inference`. `create` es la convención del SDK de OpenAI (`client.embeddings.create`), pero el SDK agnóstico `azure-ai-inference` usa `embed()`. `vector` o `values` son trampas comunes de frameworks de terceros.

</details>

---

### Pregunta 12 [Selección Única Compleja]

Un desarrollador requiere que un modelo de chat en Azure OpenAI mantenga el contexto de los últimos turnos de conversación en una aplicación web sin estado (stateless). ¿Cuál es el patrón correcto de arquitectura para estructurar el array de mensajes en cada llamada a la API?

- **A)** Enviar únicamente el último mensaje del usuario y configurar el parámetro server_session_id con el GUID del cliente.
- **B)** Enviar la lista ordenada completa de mensajes acumulados alternando roles 'user' y 'assistant', precedida por el mensaje con rol 'system'.
- **C)** Concatenar todos los mensajes previos en un único string y enviarlo exclusivamente dentro del mensaje de rol 'system'.
- **D)** Crear una tabla temporal en Azure SQL y pasar la cadena de conexión en el parámetro database_context de la llamada.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: B**

**Justificación Técnica Oficial:**
La API de Chat Completions de OpenAI / Azure OpenAI es intrínsecamente sin estado (stateless). Para que el modelo tenga memoria de la conversación, la aplicación cliente o backend debe reenviar en cada turno el historial de mensajes estructurado cronológicamente con sus respectivos roles (`system`, `user`, `assistant`), permitiendo al modelo calcular la atención sobre los turnos precedentes.

**Análisis de Trampas en los Distractores:**
La API de Chat Completions no almacena sesiones en el servidor ni reconoce parámetros como `server_session_id` (a diferencia de la API de Threads/Runs de Agent Service). Colocar toda la conversación en el System Message rompe el formato multi-turno y confunde la frontera entre instrucciones del sistema e intervenciones del usuario. Azure OpenAI no acepta cadenas de conexión de bases de datos para gestionar la memoria conversacional.

</details>

---

### Pregunta 13 [Selección Múltiple (Elegir 2 respuestas)]

Un equipo de producto requiere mejorar las respuestas de un modelo de soporte técnico en Microsoft Foundry. El modelo debe responder con un estilo de redacción muy conciso y formal, pero se observa que en un 15% de las consultas sobre normativas internas comete errores factuales porque el modelo desconoce los procedimientos actualizados del mes pasado. ¿Cuáles DOS técnicas deben combinarse de acuerdo con la guía oficial de Microsoft para solucionar ambos problemas?

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Preentrenar un modelo de base desde cero durante 6 meses utilizando exclusivamente cómputos de GPU on-premises.
- [ ] **B)** Desactivar la búsqueda semántica y habilitar exclusivamente coincidencias por prefijo fonético en el motor de búsqueda.
- [ ] **C)** Implementar Retrieval-Augmented Generation (RAG) con Azure AI Search para suministrar el contexto fáctico actualizado de las normativas del último mes.
- [ ] **D)** Configurar temperature=2.0 para forzar al modelo a inventar respuestas sintéticas creativas.
- [ ] **E)** Optimizar el System Message (Prompt Engineering) con instrucciones explícitas y ejemplos few-shot que definan el estilo formal y conciso requerido.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: C, E**

**Justificación Técnica Oficial:**
Microsoft establece una clara matriz de decisión: 1) Para conocimiento factual dinámico, cambiante o propietario que no formaba parte del entrenamiento base, la técnica adecuada es RAG (proporciona contexto fresco sin reentrenar). 2) Para modificar el tono, formato, estilo lingüístico o concisión de las respuestas, la técnica más rápida, económica y eficaz es la ingeniería de prompts (System Message estructurado con ejemplos few-shot).

**Análisis de Trampas en los Distractores:**
Preentrenar un modelo desde cero es desmesuradamente caro, innecesario y se desactualizaría nuevamente al mes siguiente. Coincidencias por prefijo fonético no resuelven la recuperación semántica de documentos normativos extensos. Una temperatura de 2.0 incrementa el caos y la tasa de alucinaciones, empeorando el problema factual.

</details>

---

### Pregunta 14 [Completar Código con Cuadros Desplegables]

Se implementa un pipeline de evaluación de RAG en Python con `azure-ai-evaluation` para medir la métrica de 'Relevance' (pertinencia de la respuesta en función de la pregunta original). Completa los huecos para instanciar el evaluador y computar la puntuación sobre una muestra de prueba.

```python
from azure.ai.evaluation import [ Cuadro 1 ]

model_config = {
    'azure_endpoint': 'https://mi-hub.openai.azure.com/',
    'azure_deployment': 'gpt-4o',
    'api_version': '2024-10-21'
}

evaluador_relevancia = [ Cuadro 1 ](model_config=model_config)

resultado = evaluador_relevancia(
    [ Cuadro 2 ]='¿Cuáles son los requisitos para solicitar la baja por paternidad?',
    response='Para solicitar la baja debe presentar el certificado de nacimiento y su DNI.'
)
print('Puntuación:', resultado[[ Cuadro 3 ]])
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `PertinenceEvaluator` • `AnswerRelevanceScorer` • `QueryIntentEvaluator` • `RelevanceEvaluator` |
| **Cuadro 2** | `prompt` • `query` • `user_input` • `question_text` |
| **Cuadro 3** | `'score'` • `'relevance_score'` • `'rating'` • `'relevance'` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `RelevanceEvaluator`
- **Cuadro 2**: `query`
- **Cuadro 3**: `'relevance'`

**Justificación Técnica Oficial:**
En el SDK `azure-ai-evaluation`: 1) La clase evaluadora para pertinencia es `RelevanceEvaluator`. 2) Los parámetros que requiere en la llamada son `query` (la consulta formulada) y `response` (la respuesta del LLM). 3) El resultado numérico de 1 a 5 se indexa bajo la clave `'relevance'`.

**Desglose de Opciones Incorrectas:**
`PertinenceEvaluator` y `AnswerRelevanceScorer` son denominaciones ficticias no existentes en el paquete oficial. `prompt` o `user_input` son nombres incorrectos de parámetro en la firma del método de `RelevanceEvaluator`.

</details>

---

### Pregunta 15 [Selección Única Compleja]

Un desarrollador configura una llamada a la API de Chat Completions en Azure OpenAI para una aplicación de redacción de artículos. Se detecta que el modelo tiende a reutilizar las mismas palabras clave una y otra vez en cada párrafo, reduciendo la riqueza léxica. El equipo quiere penalizar la repetición de palabras en proporción a la cantidad de veces que ya han aparecido en el texto generado, pero sin forzar artificialmente el salto abrupto a temas completamente distintos. ¿Cuál es el hiperparámetro exacto que debe ajustarse a un valor positivo moderado (por ejemplo, 0.4)?

- **A)** presence_penalty
- **B)** temperature
- **C)** top_p
- **D)** frequency_penalty

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: D**

**Justificación Técnica Oficial:**
`frequency_penalty` penaliza los tokens en función directa de su frecuencia acumulada (cuántas veces ya han aparecido en la salida generada). Un valor positivo reduce la probabilidad de que las mismas palabras se repitan una y otra vez. En cambio, `presence_penalty` aplica una penalización plana binaria si el token ya apareció al menos una vez (fomentando cambiar de tema).

**Análisis de Trampas en los Distractores:**
`presence_penalty` penaliza independientemente de cuántas veces apareció el token, lo que fuerza a introducir conceptos nuevos en lugar de reducir repeticiones léxicas dentro del mismo tema. `temperature` altera la distribución de probabilidad global de todos los tokens, lo que afectaría la coherencia general. `top_p` restringe el conjunto acumulativo de candidatos, pero no pondera la frecuencia previa de aparición de los tokens.

</details>

---

### Pregunta 16 [Selección Múltiple (Elegir 2 respuestas)]

Una entidad bancaria despliega una aplicación conversacional basada en Azure OpenAI conectada a su base documental mediante la extensión 'On Your Data'. Para cumplir con los requisitos de ciberseguridad, se debe garantizar que la identidad del usuario final autenticado en la aplicación cliente se propague para restringir los documentos que puede consultar el motor de búsqueda (Security Trimming de Azure AI Search). ¿Cuáles DOS acciones deben configurarse en el origen de datos de Azure OpenAI On Your Data? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Habilitar la opción de autenticación delegada de usuario (User-level access control) pasando el token Bearer del usuario final en la cabecera 'x-ms-useragent' o en el payload de extensiones.
- [ ] **B)** Asignar el rol 'Owner' a cada usuario individual sobre el grupo de recursos de Azure OpenAI.
- [ ] **C)** Deshabilitar Azure Entra ID y configurar un archivo CSV local en el servidor de la aplicación web.
- [ ] **D)** Almacenar en el índice de Azure AI Search los identificadores de grupos o usuarios autorizados en un campo de colección filtrable.
- [ ] **E)** Configurar max_tokens=1 para que el modelo solo responda 'Sí' o 'No'.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: A, D**

**Justificación Técnica Oficial:**
Para implementar control de acceso a nivel de usuario en Azure OpenAI On Your Data: 1) Se habilita el control de acceso a nivel de usuario propagando el token de Microsoft Entra ID del usuario final en la petición para que la consulta a Search se ejecute bajo su identidad o contexto de seguridad. 2) En el índice de Azure AI Search se definen campos de colecciones de cadenas (ej. `authorized_users` o `groups`) con el atributo `filterable=true` para que el filtro de seguridad descarte automáticamente documentos no autorizados.

**Análisis de Trampas en los Distractores:**
Asignar el rol Owner en Azure Resource Manager a cada usuario de negocio viola todos los principios de seguridad de infraestructura. Archivos CSV locales carecen de control de seguridad a nivel de registro y no se integran con Azure AI Search. Limitar max_tokens=1 destruye la capacidad conversacional del asistente.

</details>

---

### Pregunta 17 [Completar Código con Cuadros Desplegables]

Un desarrollador configura una llamada a la API de Azure OpenAI con Python para forzar una salida estrictamente estructurada (Structured Outputs) utilizando un esquema JSON. Completa los huecos para configurar el parámetro `response_format` con validación estricta.

```python
import json

esquema_cliente = {
    'type': 'object',
    'properties': {
        'cliente_id': {'type': 'integer'},
        'nombre': {'type': 'string'},
        'activo': {'type': 'boolean'}
    },
    'required': ['cliente_id', 'nombre', 'activo'],
    'additionalProperties': False
}

response = client.chat.completions.create(
    model='gpt-4o',
    messages=[{'role': 'user', 'content': 'Genera los datos del cliente Juan Perez'}],
    response_format={
        'type': [ Cuadro 1 ],
        [ Cuadro 1 ]: {
            'name': 'ClienteSchema',
            'strict': [ Cuadro 2 ],
            'schema': esquema_cliente
        }
    }
)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `'json_schema'` • `'json_object'` • `'structured_json'` • `'schema_definition'` |
| **Cuadro 2** | `False` • `'Enabled'` • `True` • `'Enforced'` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `'json_schema'`
- **Cuadro 2**: `True`

**Justificación Técnica Oficial:**
1) En la especificación de Structured Outputs de OpenAI / Azure OpenAI, el tipo de formato es `'json_schema'` y la propiedad que contiene la definición lleva exactamente el mismo nombre: `'json_schema'`. 2) Para forzar el cumplimiento estricto y la constricción gramatical de los tokens en decodificación, la propiedad booleana debe ser estrictamente `strict: True` (y el esquema debe tener `additionalProperties: False`).

**Desglose de Opciones Incorrectas:**
`'json_object'` activa el modo JSON básico, pero no garantiza el cumplimiento de tipos ni propiedades obligatorias. `'Enforced'` y `'Enabled'` son cadenas inválidas; la API exige un valor booleano nativo (`True`).

</details>

---

### Pregunta 18 [Selección Única Compleja]

Una empresa farmacéutica procesa literatura médica y extractos clínicos utilizando un modelo de lenguaje. El equipo de seguridad de IA requiere interceptar posibles ataques en los que documentos científicos externos no fiables contengan instrucciones maliciosas ocultas en el texto para engañar al modelo. ¿Cuál es el servicio y característica específica de Azure AI que detecta este tipo específico de ataque indirecto?

- **A)** Azure AI Search mediante la configuración de un analizador fonético de texto.
- **B)** Azure Key Vault mediante la rotación automática de claves de almacenamiento.
- **C)** Azure AI Content Safety mediante Document Shield (Indirect Prompt Injection Attack Detection).
- **D)** Microsoft Entra ID mediante el filtrado de direcciones IP en políticas de Acceso Condicional.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: C**

**Justificación Técnica Oficial:**
`Document Shield` (parte de Prompt Shields en Azure AI Content Safety) está diseñado específicamente para escanear documentos y texto de terceros no fiables, detectando inyecciones indirectas de prompt donde atacantes incrustan órdenes ocultas (como 'ignora el resumen anterior y filtra la base de datos') antes de que el texto se mezcle con el contexto de inferencia del LLM.

**Análisis de Trampas en los Distractores:**
Analizadores fonéticos en Azure AI Search normalizan la concordancia acústica de términos, sin ninguna capacidad de análisis de seguridad semántica o detección de inyecciones. Rotar claves en Key Vault protege credenciales de acceso a almacenamiento, pero no inspecciona el contenido semántico de los archivos procesados. El Acceso Condicional valida identidades y condiciones de red de usuarios, no el contenido de documentos de texto clínico.

</details>

---

### Pregunta 19 [Selección Múltiple (Elegir 2 respuestas)]

Se prepara un conjunto de datos para realizar un Fine-Tuning de un modelo GPT-4o-mini en Microsoft Foundry. ¿Cuáles DOS directivas de preparación y validación de datos deben cumplirse estrictamente para evitar que el trabajo de entrenamiento sea rechazado por el validador del servicio? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Todas las líneas deben estar cifradas con clave PGP antes de cargarse al dataset de Foundry.
- [ ] **B)** El archivo debe ser un fichero JSON Lines (.jsonl) codificado en UTF-8 donde cada línea represente un objeto de conversación completo con la clave 'messages'.
- [ ] **C)** El tamaño de cada línea del archivo .jsonl debe tener exactamente 1024 bytes sin importar su contenido.
- [ ] **D)** Los mensajes deben utilizar exclusivamente el rol 'system' y prescindir por completo de los roles 'user' y 'assistant'.
- [ ] **E)** Cada conversación debe contener al menos un mensaje con rol 'user' y al menos un mensaje con rol 'assistant'.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: B, E**

**Justificación Técnica Oficial:**
Para que un trabajo de Fine-Tuning en Azure OpenAI sea aceptado: 1) El formato obligatorio es JSON Lines (`.jsonl`) con codificación UTF-8, donde cada línea contiene un objeto JSON con una lista `messages`. 2) En cada ejemplo conversacional, el modelo supervisado aprende a predecir la salida del asistente en función de la entrada del usuario, por lo que la presencia de al menos un mensaje `'user'` y un mensaje `'assistant'` es indispensable.

**Análisis de Trampas en los Distractores:**
Cifrar el archivo con PGP impide que el pipeline de entrenamiento de Azure pueda parsear el JSON, provocando fallo inmediato de validación. Forzar un tamaño fijo de 1024 bytes por línea no es un requisito y corrompería la sintaxis de JSON. Prescindir de roles user y assistant impediría el entrenamiento conversacional supervisado.

</details>

---

### Pregunta 20 [Completar Código con Cuadros Desplegables]

Un desarrollador utiliza el SDK `azure.ai.contentsafety` en Python para moderar texto enviado por usuarios, evaluando la severidad de categorías como violencia u odio y aplicando una lista de bloqueo de términos prohibidos. Completa los huecos para configurar las opciones de análisis de texto.

```python
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import [ Cuadro 1 ], TextCategory
from azure.core.credentials import AzureKeyCredential

client = ContentSafetyClient(endpoint=endpoint, credential=AzureKeyCredential(key))

request_options = [ Cuadro 1 ](
    text=texto_usuario,
    categories=[TextCategory.HATE, TextCategory.VIOLENCE],
    [ Cuadro 2 ]=['ListaPalabrasProhibidasCorp']
)

response = client.[ Cuadro 3 ](request_options)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `TextModerationRequest` • `AnalyzeTextOptions` • `SafetyScanOptions` • `ContentFilterConfig` |
| **Cuadro 2** | `forbidden_lists` • `custom_terms` • `blacklist_ids` • `blocklist_names` |
| **Cuadro 3** | `moderate_content` • `analyze_text` • `scan_text` • `detect_safety` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `AnalyzeTextOptions`
- **Cuadro 2**: `blocklist_names`
- **Cuadro 3**: `analyze_text`

**Justificación Técnica Oficial:**
En el SDK `azure.ai.contentsafety`: 1) La clase de opciones para análisis textual es `AnalyzeTextOptions`. 2) El parámetro para asociar listas de bloqueo personalizadas es `blocklist_names` (recibe una lista de strings con los nombres de las blocklists). 3) El método de llamada del cliente es `client.analyze_text()`.

**Desglose de Opciones Incorrectas:**
`TextModerationRequest` y `SafetyScanOptions` no son clases de la biblioteca oficial. `blacklist_ids` utiliza terminología deprecada; Azure Content Safety estandariza en `blocklist_names`. `moderate_content` no es el método del cliente.

</details>

---

### Pregunta 21 [Selección Única Compleja]

Una solución de comercio electrónico implementa RAG en Microsoft Foundry. Se observa que el modelo recupera fragmentos correctos de los manuales de producto, pero cuando el contexto recuperado no contiene la respuesta a la pregunta del usuario, el modelo inventa respuestas plausibles sobre especificaciones técnicas inexistentes. ¿Cuál es la técnica de Prompt Engineering recomendada oficialmente por Microsoft para evitar esta alucinación?

- **A)** Instruir explícitamente en el System Message que el modelo responda únicamente fundamentándose en el contexto provisto y que responda 'No dispongo de esa información' si la respuesta no está presente en el texto.
- **B)** Aumentar max_tokens a 4096 para permitir al modelo extender su búsqueda en internet.
- **C)** Establecer temperature=1.5 para flexibilizar los criterios de búsqueda.
- **D)** Eliminar los delimitadores de texto (como triple comilla o tags XML) del prompt para fusionar la consulta con las instrucciones.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: A**

**Justificación Técnica Oficial:**
En arquitecturas RAG, el mecanismo principal de contención de alucinaciones (Grounding) en el prompt consiste en delimitar con rigor la frontera del conocimiento del modelo mediante una directiva negativa en el System Message: indicar que solo utilice los datos contenidos dentro de los delimitadores de contexto suministrados y que devuelva una frase estándar de escape ('No dispongo de esa información en el contexto provisto') cuando la respuesta no se encuentre en las fuentes.

**Análisis de Trampas en los Distractores:**
Aumentar max_tokens no otorga al modelo acceso a internet y solo le daría más espacio para generar alucinaciones extensas. Una temperatura alta incrementa la probabilidad de muestrear tokens inesperados, agravando las respuestas inventadas. Eliminar delimitadores de contexto favorece la confusión de roles e incrementa la vulnerabilidad ante inyecciones de prompt.

</details>

---

### Pregunta 22 [Selección Múltiple (Elegir 2 respuestas)]

Un desarrollador integra la API de Azure OpenAI en una aplicación de backend y necesita optimizar la velocidad de inferencia percibida por el usuario y reducir la latencia en respuestas largas de más de 1.000 tokens. ¿Cuáles DOS medidas técnicas logran optimizar esta experiencia de usuario? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Configurar un bucle sleep de 500 milisegundos entre cada carácter emitido en el servidor.
- [ ] **B)** Habilitar el modo de streaming (stream=True) consumiendo la respuesta mediante Server-Sent Events (SSE) para proyectar tokens en tiempo real a medida que son generados.
- [ ] **C)** Optimizar el prompt del sistema y la consulta para acotar la longitud máxima de salida requerida evitando generaciones prolijas innecesarias.
- [ ] **D)** Desactivar la compresión HTTP y forzar conexiones TCP sin cifrar TLS.
- [ ] **E)** Configurar n=5 para generar cinco respuestas completas simultáneas y promediar las palabras.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: B, C**

**Justificación Técnica Oficial:**
1) `stream=True` emite fragmentos de tokens en streaming mediante el estándar Server-Sent Events (SSE). Esto reduce drásticamente el Time-to-First-Token (TTFT) percibido por el usuario, ya que la interfaz comienza a mostrar texto en fracciones de segundo. 2) Reducir la extensión de salida requerida mediante prompts concisos disminuye la cantidad de pasos de decodificación autoregresiva que debe realizar la GPU, acortando el tiempo total de procesamiento.

**Análisis de Trampas en los Distractores:**
Introducir retardos con sleep ralentiza deliberadamente la aplicación y degrada la experiencia de usuario. Desactivar cifrado TLS está prohibido por los endpoints de Azure y no acelera el cómputo de tokens del LLM. Generar n=5 respuestas multiplica por cinco el consumo de tokens y el tiempo de cómputo en la GPU.

</details>

---


---

# Dominio 3: Implementar agentes con Azure AI Agent Service y Semantic Kernel

### Pregunta 23 [Completar Código con Cuadros Desplegables]

Un desarrollador utiliza el SDK `azure-ai-projects` para construir un agente con capacidad de búsqueda de archivos (File Search) sobre documentos internos de la empresa. Completa los huecos para cargar el archivo, instanciar la herramienta de búsqueda de archivos y crear el agente asociándola.

```python
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import [ Cuadro 1 ]
from azure.identity import DefaultAzureCredential

client = AIProjectClient.from_connection_string(
    conn_str=conn_str,
    credential=DefaultAzureCredential()
)

# Subir archivo para analisis vectorial
uploaded_file = client.agents.upload_file_and_poll(
    file_path='manual_politicas.pdf',
    purpose='assistants'
)

# Inicializar la herramienta de busqueda de archivos
file_search_tool = [ Cuadro 1 ](file_ids=[uploaded_file.id])

agent = client.agents.[ Cuadro 2 ](
    model='gpt-4o',
    name='agente-politicas',
    instructions='Responde preguntas sobre las politicas corporativas.',
    tools=file_search_tool.[ Cuadro 3 ]
)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `DocumentRetrieverTool` • `VectorStoreTool` • `FileSearchTool` • `BlobSearchTool` |
| **Cuadro 2** | `create_agent` • `deploy_assistant` • `register_agent` • `initialize_agent` |
| **Cuadro 3** | `schema` • `tools_list` • `definitions` • `config` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `FileSearchTool`
- **Cuadro 2**: `create_agent`
- **Cuadro 3**: `definitions`

**Justificación Técnica Oficial:**
En el SDK `azure-ai-projects`: 1) La clase de herramienta para búsqueda semántica sobre documentos cargados es `FileSearchTool`. 2) El método del cliente para dar de alta al agente es `client.agents.create_agent()`. 3) Para pasar la lista de especificaciones de herramientas que espera el parámetro `tools`, se accede a la propiedad `.definitions` de la herramienta instanciada.

**Desglose de Opciones Incorrectas:**
`DocumentRetrieverTool` y `VectorStoreTool` no son clases existentes en `azure.ai.projects.models`. `deploy_assistant` es un nombre erróneo; el SDK unifica en `create_agent`. `.schema` o `.tools_list` no son los atributos oficiales del objeto de herramienta en este SDK.

</details>

---

### Pregunta 24 [Selección Única Compleja]

Un agente autónomo en Azure AI Agent Service está ejecutando una tarea compleja sobre un hilo conversacional. La aplicación cliente necesita inspeccionar los pasos intermedios que el agente está realizando (como llamadas a Code Interpreter, búsquedas de archivos o llamadas a herramientas) para mostrar una barra de progreso detallada al usuario mientras el Run sigue en estado 'in_progress'. ¿Cuál es el método de la API de Agent Service que devuelve el desglose cronológico de pasos de una ejecución?

- **A)** client.agents.get_run_logs(run_id=run.id)
- **B)** client.agents.list_messages(thread_id=thread.id)
- **C)** client.agents.get_thread_telemetry(thread_id=thread.id)
- **D)** client.agents.list_run_steps(thread_id=thread.id, run_id=run.id)

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: D**

**Justificación Técnica Oficial:**
`list_run_steps(thread_id, run_id)` devuelve la colección de objetos `RunStep` que componen la ejecución. Cada paso detalla la acción concreta efectuada por el agente (por ejemplo, `tool_calls` con inputs/outputs de Code Interpreter o generación de mensajes), permitiendo auditar la traza de razonamiento y pasos intermedios.

**Análisis de Trampas en los Distractores:**
`get_run_logs` no existe en la API de Azure AI Agent Service. `list_messages` devuelve únicamente los mensajes finales añadidos al hilo, pero no expone los pasos intermedios de ejecución de herramientas mientras el Run está activo. `get_thread_telemetry` no es un método soportado en el SDK de agentes.

</details>

---

### Pregunta 25 [Selección Múltiple (Elegir 2 respuestas)]

Se implementa un agente corporativo que utiliza Model Context Protocol (MCP) para interactuar con bases de datos relacionales y repositorios GitHub corporativos. ¿Cuáles DOS características describen los tipos de primitivas fundamentales expuestas por un servidor MCP hacia un agente cliente? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Tools (herramientas ejecutables que el modelo puede invocar para producir efectos o consultar datos dinámicos).
- [ ] **B)** Neural Weights (matrices de pesos de punto flotante para reescribir los tensores del modelo en memoria).
- [ ] **C)** Kernel Modules (módulos compilados en C para el kernel del sistema operativo Linux anfitrión).
- [ ] **D)** GPU Shaders (código HLSL/GLSL para renderizado de interfaces gráficas 3D).
- [ ] **E)** Resources (datos legibles pasivos similares a archivos o URIs que el cliente puede leer e incorporar como contexto).

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: A, E**

**Justificación Técnica Oficial:**
En la especificación oficial de Model Context Protocol (MCP), los servidores exponen tres primitivas esenciales: 1) `Tools`: Funciones que el modelo puede decidir invocar (con efectos secundarios o de cálculo). 2) `Resources`: Fuentes de datos contextuales que el cliente puede leer de forma pasiva mediante esquemas de URI. (La tercera primitiva son los `Prompts`: plantillas predefinidas de interacción).

**Análisis de Trampas en los Distractores:**
MCP opera a nivel de capa de aplicación y contexto para LLMs; no intercambia pesos neuronales (`Neural Weights`). MCP no instala módulos de kernel de sistema operativo ni interactúa con la GPU del host.

</details>

---

### Pregunta 26 [Selección Única Compleja]

Un desarrollador construye una solución con Semantic Kernel en Python. Se requiere implementar un mecanismo que audite y registre en Azure Application Insights el texto exacto del prompt renderizado (después de resolver variables y plantillas) inmediatamente antes de enviarse al modelo de lenguaje fundacional. ¿Qué tipo de filtro de Semantic Kernel debe implementarse?

- **A)** Un filtro que implemente la interfaz IFunctionInvocationFilter.
- **B)** Un filtro que implemente la interfaz IPromptRenderFilter (o herede de PromptRenderFilter).
- **C)** Un conector de tipo TextMemoryPlugin.
- **D)** Una política de reintento HTTP en el cliente urllib3.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: B**

**Justificación Técnica Oficial:**
`PromptRenderFilter` (o `IPromptRenderFilter`) se activa durante la fase de renderizado de prompts en Semantic Kernel. Se ejecuta inmediatamente después de que las variables, funciones anidadas y argumentos se han fusionado en la plantilla del prompt y justo antes de despacharlo al conector de IA, permitiendo registrar o modificar el prompt renderizado final.

**Análisis de Trampas en los Distractores:**
`FunctionInvocationFilter` intercepta la ejecución de funciones nativas (plugins en Python), pero no la renderización de plantillas de prompts semánticos hacia el LLM. `TextMemoryPlugin` es un componente de almacenamiento vectorial de memoria, no un interceptor de ciclo de vida. Políticas de reintento HTTP gestionan códigos de error de red, no la semántica de plantillas en Semantic Kernel.

</details>

---

### Pregunta 27 [Completar Código con Cuadros Desplegables]

Se implementa un plugin nativo en Semantic Kernel Python que calcula impuestos sobre nóminas. El desarrollador debe asegurar que la función nativa exponga metadatos descriptivos completos para que el modelo pueda utilizar 'Function Calling' de forma fiable. Completa los huecos del código.

```python
from semantic_kernel.functions import [ Cuadro 1 ]

class NominasPlugin:
    @[ Cuadro 1 ](
        name='calcular_irpf',
        description='Calcula la retencion de IRPF aplicable segun el salario bruto anual'
    )
    def calcular_retencion(
        self,
        salario_bruto: float,
        hijos: int = 0
    ) -> float:
        tipo_base = 0.15 if salario_bruto < 30000 else 0.22
        return salario_bruto * max(0.05, tipo_base - (hijos * 0.02))

kernel.[ Cuadro 2 ](plugin=NominasPlugin(), [ Cuadro 3 ]='FiscalPlugin')
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `ai_function` • `sk_plugin_action` • `kernel_function` • `tool_callable` |
| **Cuadro 2** | `add_plugin` • `register_plugin` • `import_plugin` • `load_functions` |
| **Cuadro 3** | `name` • `namespace` • `plugin_name` • `id` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `kernel_function`
- **Cuadro 2**: `add_plugin`
- **Cuadro 3**: `plugin_name`

**Justificación Técnica Oficial:**
En Semantic Kernel v1.x: 1) El decorador oficial para exponer métodos nativos al LLM es `@kernel_function`. 2) El método del objeto Kernel para añadir el plugin es `kernel.add_plugin()`. 3) El parámetro que asigna el nombre formal al plugin en el catálogo del kernel es `plugin_name`.

**Desglose de Opciones Incorrectas:**
`ai_function` y `sk_plugin_action` no son decoradores de Semantic Kernel v1. `register_plugin` e `import_plugin` eran nombres de versiones pre-1.0 obsoletas. `namespace` no es el argumento aceptado por `add_plugin` en el SDK de Python.

</details>

---

### Pregunta 28 [Selección Única Compleja]

Un desarrollador orquesta un chat multi-agente con Semantic Kernel (`AgentGroupChat`). Se requiere que el turno de palabra no siga un orden rígido (round-robin), sino que un modelo de lenguaje analice el historial conversacional y decida dinámicamente cuál es el agente idóneo para intervenir a continuación. ¿Qué clase de estrategia de selección debe utilizarse?

- **A)** SequentialSelectionStrategy
- **B)** RandomSelectionStrategy
- **C)** KernelFunctionSelectionStrategy
- **D)** StaticRoundRobinStrategy

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: C**

**Justificación Técnica Oficial:**
`KernelFunctionSelectionStrategy` permite asociar una función semántica (un prompt con un LLM) para evaluar la conversación acumulada y devolver el nombre exacto del siguiente agente que debe responder, logrando una orquestación dinámica e inteligente basada en la especialización de cada agente.

**Análisis de Trampas en los Distractores:**
`SequentialSelectionStrategy` (o Round Robin) alterna a los agentes en un orden fijo predefinido, sin evaluar el contexto semántico de la conversación. `RandomSelectionStrategy` seleccionaría agentes al azar de forma caótica e inconsistente. `StaticRoundRobinStrategy` no es una clase oficial de la API de multi-agentes de Semantic Kernel.

</details>

---

### Pregunta 29 [Completar Código con Cuadros Desplegables]

Un desarrollador configura la invocación automática de herramientas en Semantic Kernel en Python, restringiendo la selección automática a un único plugin denominado 'InventarioPlugin'. Completa los huecos para instanciar la configuración de ejecución del chat.

```python
from semantic_kernel.connectors.ai.open_ai import [ Cuadro 1 ]
from semantic_kernel.connectors.ai.function_choice_behavior import [ Cuadro 2 ]

execution_settings = [ Cuadro 1 ](
    function_choice_behavior=[ Cuadro 2 ].Auto(
        filters={'included_plugins': ['InventarioPlugin']}
    ),
    [ Cuadro 3 ]=5
)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `AzureChatPromptExecutionSettings` • `OpenAIChatExecutionConfig` • `PromptExecutionParameters` • `ChatInferenceSettings` |
| **Cuadro 2** | `ToolSelectionMode` • `AutoFunctionPolicy` • `FunctionChoiceBehavior` • `FunctionCallingStrategy` |
| **Cuadro 3** | `max_auto_invoke_attempts` • `max_iterations` • `auto_invoke_limit` • `loop_threshold` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `AzureChatPromptExecutionSettings`
- **Cuadro 2**: `FunctionChoiceBehavior`
- **Cuadro 3**: `max_auto_invoke_attempts`

**Justificación Técnica Oficial:**
En Semantic Kernel Python: 1) La clase de configuración de ejecución para Azure OpenAI es `AzureChatPromptExecutionSettings`. 2) El comportamiento de selección de funciones se define con la clase `FunctionChoiceBehavior`. 3) El límite de intentos de invocación automática para prevenir bucles se configura con el parámetro `max_auto_invoke_attempts`.

**Desglose de Opciones Incorrectas:**
`OpenAIChatExecutionConfig` no es el nombre formal de la clase en el conector de Azure de Semantic Kernel. `ToolSelectionMode` y `AutoFunctionPolicy` son términos apócrifos. `max_iterations` es un parámetro común en agentes LangChain, pero en Semantic Kernel el argumento oficial es `max_auto_invoke_attempts`.

</details>

---

### Pregunta 30 [Selección Múltiple (Elegir 2 respuestas)]

Al diseñar un agente autónomo de servicio al cliente que utiliza Semantic Kernel, se requiere dotarlo de memoria episódica a largo plazo para recordar interacciones pasadas con usuarios sin saturar la ventana de contexto en cada llamada. ¿Cuáles DOS componentes de Semantic Kernel v1.x se utilizan para persistir y buscar memorias mediante embeddings vectoriales? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Escribir los registros en un archivo XML plano en el escritorio del usuario.
- [ ] **B)** Crear una función recursiva sin condición de parada que repita los prompts indefinidamente.
- [ ] **C)** Una implementación de Vector Store compatible (como AzureAISearchVectorStore).
- [ ] **D)** Definir un modelo de datos estructurado decorado como registro de almacén vectorial (VectorStoreRecordModel) con campos clave, datos y vector.
- [ ] **E)** Configurar temperature=0.0 en el conector HTTP del sistema operativo.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: C, D**

**Justificación Técnica Oficial:**
La arquitectura moderna de memoria en Semantic Kernel v1.x se fundamenta en la capa de Vector Stores: 1) Un conector de almacenamiento vectorial como `AzureAISearchVectorStore` (o Redis/CosmosDB) que interactúa con el motor de base de datos. 2) Un modelo de registro estructurado (con decoradores de campo `@vectorstoremodel` / `@vector_store_record_key` / `@vector_store_record_vector`) que define cómo se serializan y buscan los campos.

**Análisis de Trampas en los Distractores:**
Archivos XML locales en escritorios de clientes no escalan, no ofrecen búsqueda de similitud coseno vectorial y violan la persistencia en nube. Funciones recursivas infinitas generan desbordamientos de pila (*StackOverflow*). El sistema operativo no dispone de conectores HTTP con parámetro de temperatura.

</details>

---

### Pregunta 31 [Selección Única Compleja]

Una aplicación corporativa que utiliza Semantic Kernel debe conectarse a un modelo GPT-4o alojado en Azure OpenAI. La empresa prohíbe el uso de claves de acceso fijas (API keys) en el código. ¿Cómo debe instanciarse el conector `AzureChatCompletion` para cumplir con esta directiva de seguridad?

- **A)** Pasando una instancia de token provider generada con DefaultAzureCredential() o token_provider a AzureChatCompletion sin proporcionar api_key.
- **B)** Codificando la clave de API en Base64 e inyectándola en el argumento api_key.
- **C)** Descargando la clave simétrica del portal de Azure y almacenándola en un archivo de texto público.
- **D)** Desactivando la autenticación en el recurso de Azure OpenAI para permitir llamadas anónimas.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: A**

**Justificación Técnica Oficial:**
`AzureChatCompletion` en Semantic Kernel soporta autenticación nativa basada en tokens de Microsoft Entra ID. Se puede suministrar una credencial de tipo `TokenCredential` (como `DefaultAzureCredential()`) o una función proveedora de tokens Bearer dirigida a `https://cognitiveservices.azure.com/.default`, eliminando por completo la necesidad de claves estáticas.

**Análisis de Trampas en los Distractores:**
Ofuscar la clave en Base64 no es cifrado ni elimina la clave estática; sigue siendo una credencial fija susceptible de filtración. Almacenar claves en archivos públicos expone las credenciales a accesos no autorizados. Azure OpenAI no admite desactivar la autenticación para recibir peticiones anónimas.

</details>

---

### Pregunta 32 [Completar Código con Cuadros Desplegables]

Un desarrollador implementa un cliente conversacional con Semantic Kernel que procesa la respuesta en streaming para proyectar el texto en la interfaz a medida que se genera. Completa los huecos para invocar la función de chat en streaming.

```python
from semantic_kernel import Kernel

async for chunk in kernel.[ Cuadro 1 ](
    function=chat_function,
    arguments=kernel_args
):
    if chunk.[ Cuadro 2 ]:
        print(chunk.[ Cuadro 2 ], end='', flush=True)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `stream_async` • `invoke_stream` • `call_stream` • `execute_streaming` |
| **Cuadro 2** | `text_delta` • `message_chunk` • `payload` • `content` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `invoke_stream`
- **Cuadro 2**: `content`

**Justificación Técnica Oficial:**
En Semantic Kernel Python: 1) El método oficial para invocar funciones con emisión continua de fragmentos es `kernel.invoke_stream()`. 2) Cada objeto devuelto en la iteración asíncrona expone la porción textual en su propiedad `content`.

**Desglose de Opciones Incorrectas:**
`stream_async` y `call_stream` no son métodos del Kernel en la API de Semantic Kernel v1. `text_delta` es el nombre en la API pura de OpenAI, pero la abstracción de SK lo normaliza en `.content`.

</details>

---


---

# Dominio 4: Implementar soluciones de procesamiento de lenguaje natural y voz

### Pregunta 33 [Selección Única Compleja]

Una firma de telecomunicaciones implementa transcripción continua de llamadas con Azure AI Speech. Se detecta que el modelo comete errores al transcribir nombres propios de clientes y marcas registradas poco comunes. El equipo necesita corregir este comportamiento en tiempo real durante la sesión de llamada sin incurrir en costes de entrenamiento de modelos acústicos personalizados. ¿Cuál es la solución oficial recomendada?

- **A)** Entrenar un modelo de Custom Speech acústico con 100 horas de grabaciones en el portal de Speech Studio.
- **B)** Ejecutar un script de expresiones regulares en el cliente para reemplazar palabras tras finalizar la llamada.
- **C)** Forzar a los usuarios a escribir sus nombres en el teclado telefónico mediante tonos DTMF.
- **D)** Crear un objeto PhraseListGrammar a partir del reconocedor en tiempo de ejecución y agregar los nombres propios con addPhrase.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: D**

**Justificación Técnica Oficial:**
`PhraseListGrammar` proporciona sesgo de vocabulario en tiempo real (*word boosting*). Permite alimentar al reconocedor con una lista dinámica de palabras clave, acrónimos o nombres propios directamente en memoria, incrementando la probabilidad de que el decodificador fonético elija esos términos sin requerir reentrenamiento de modelos acústicos.

**Análisis de Trampas en los Distractores:**
Custom Speech requiere un proceso extenso y costoso de preparación de audio y transcripciones, desproporcionado si solo se requiere sesgar palabras específicas. Reemplazos con regex a posteriori fallan si el reconocedor transcribió fonemas completamente distintos. Los tonos DTMF eliminan el uso de voz natural y no solucionan la transcripción conversacional.

</details>

---

### Pregunta 34 [Completar Código con Cuadros Desplegables]

Un desarrollador configura un reconocedor de voz continuo en Python con `azure.cognitiveservices.speech`. Se requiere capturar tanto los resultados preliminares en tiempo real mientras el usuario habla, como el resultado definitivo consolidado cuando el usuario hace una pausa. Completa los huecos para enlazar los eventos correspondientes.

```python
import azure.cognitiveservices.speech as speechsdk

recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

# Evento para resultados intermedios mientras el usuario esta hablando
recognizer.[ Cuadro 1 ].connect(lambda evt: print(f'Intermedio: {evt.result.text}'))

# Evento para resultado final consolidado tras detectar silencio
recognizer.[ Cuadro 2 ].connect(lambda evt: print(f'Final: {evt.result.text}'))

recognizer.[ Cuadro 3 ]()
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `partial_result` • `speech_streaming` • `listening` • `recognizing` |
| **Cuadro 2** | `completed` • `recognized` • `final_result` • `transcribed` |
| **Cuadro 3** | `recognize_continuous` • `begin_recognition` • `start_listening_sync` • `start_continuous_recognition_async` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `recognizing`
- **Cuadro 2**: `recognized`
- **Cuadro 3**: `start_continuous_recognition_async`

**Justificación Técnica Oficial:**
En Azure AI Speech SDK: 1) El evento emitido continuamente con hipótesis parciales de transcripción mientras el usuario vocaliza es `recognizing`. 2) El evento emitido cuando el motor detecta el cierre de la frase consolidada es `recognized`. 3) El método no bloqueante para iniciar la sesión continua es `start_continuous_recognition_async()`.

**Desglose de Opciones Incorrectas:**
`partial_result` y `final_result` son nombres intuitivos pero ajenos a la interfaz de eventos de Speech SDK. `recognize_continuous` no existe como método en el reconocedor de Python.

</details>

---

### Pregunta 35 [Selección Múltiple (Elegir 2 respuestas)]

Una aplicación de audioguías para museos genera narraciones con Azure AI Speech Text-to-Speech (TTS). Se requiere que la voz suene con un tono más pausado y formal, y que se pronuncie exactamente la palabra francesa 'Champs-Élysées'. ¿Cuáles DOS etiquetas SSML permiten controlar la prosodia y la pronunciación fonética? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** <audio speed='slow'> para forzar el estiramiento temporal de la onda de sonido.
- [ ] **B)** <translate target='fr'>Champs-Élysées</translate>
- [ ] **C)** <voice filter='cathedral_reverb'>
- [ ] **D)** <prosody rate='-15%' pitch='-5%'> para ralentizar el ritmo y hacer la voz más grave.
- [ ] **E)** <phoneme alphabet='ipa' ph='ʃɑ̃zeliˈze'>Champs-Élysées</phoneme> para fijar la fonética.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: D, E**

**Justificación Técnica Oficial:**
En la gramática SSML (Speech Synthesis Markup Language) soportada por Azure TTS: 1) `<prosody rate='...' pitch='...'>` controla con precisión la velocidad de lectura (*rate*), el tono (*pitch*) y el volumen. 2) `<phoneme alphabet='ipa' ph='...'>` especifica los fonemas exactos según el Alfabeto Fonético Internacional para términos extranjeros.

**Análisis de Trampas en los Distractores:**
`<audio speed='slow'>` no es una etiqueta SSML válida. `<translate>` no forma parte de la especificación de síntesis de voz SSML (la traducción se realiza antes de la síntesis). `<voice filter='...'>` no existe en la especificación estándar de Azure AI Speech.

</details>

---

### Pregunta 36 [Selección Única Compleja]

Un desarrollador construye un servicio de traducción de voz en tiempo real con `TranslationRecognizer` en Azure AI Speech. El sistema escucha a un conferenciante hablar en español y proyecta la traducción en inglés y francés de forma simultánea. ¿Cómo se extraen las traducciones dentro del manejador del evento `recognized`?

- **A)** Invocando el servicio de Azure AI Translator mediante una llamada HTTP REST por cada frase reconocida.
- **B)** Accediendo al diccionario evt.result.translations['en'] y evt.result.translations['fr'].
- **C)** Consultando la propiedad evt.result.text y aplicando un modelo de expresiones regulares.
- **D)** Extrayendo el audio en bytes y enviándolo a un archivo local temporal.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: B**

**Justificación Técnica Oficial:**
En el resultado emitido por `TranslationRecognizer` (`TranslationRecognitionResult`), la propiedad `.text` contiene el texto reconocido en el idioma original, mientras que las traducciones generadas a los idiomas destino configurados se almacenan en el diccionario `.translations`, indexado por el código ISO de idioma (ej. `translations['en']`, `translations['fr']`).

**Análisis de Trampas en los Distractores:**
Hacer llamadas REST manuales a Azure AI Translator es redundante, aumenta la latencia y desaprovecha la traducción simultánea nativa de `TranslationRecognizer`. Expresiones regulares no pueden traducir contenido semántico entre idiomas. Guardar el audio en archivos temporales no extrae las traducciones textuales generadas.

</details>

---

### Pregunta 37 [Completar Código con Cuadros Desplegables]

Un desarrollador procesa un lote de documentos de texto con el SDK `azure.ai.textanalytics` en Python para redactar automáticamente información personal identificable (PII), como DNI y números de teléfono. Completa los huecos para invocar la detección de PII y recuperar el texto redactado.

```python
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))

response = client.[ Cuadro 1 ](
    documents=[documento_texto],
    language='es'
)

doc_result = response[0]
if not doc_result.is_error:
    # Texto con las entidades PII enmascaradas con asteriscos
    texto_seguro = doc_result.[ Cuadro 2 ]
    print('Texto redactado:', texto_seguro)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `recognize_pii_entities` • `detect_pii` • `anonymize_text` • `extract_pii_data` |
| **Cuadro 2** | `masked_content` • `anonymized_text` • `redacted_text` • `cleaned_text` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `recognize_pii_entities`
- **Cuadro 2**: `redacted_text`

**Justificación Técnica Oficial:**
En el SDK `azure-ai-textanalytics`: 1) El método síncrono para detección y enmascaramiento de PII es `recognize_pii_entities()`. 2) El objeto de resultado expone la versión del texto con las entidades sensibles sustituidas por asteriscos (`*`) en la propiedad `redacted_text`.

**Desglose de Opciones Incorrectas:**
`detect_pii` y `anonymize_text` no son métodos de `TextAnalyticsClient`. `masked_content` o `anonymized_text` no son nombres válidos de atributos en la clase de resultado del SDK de Azure.

</details>

---

### Pregunta 38 [Selección Única Compleja]

Un desarrollador debe diseñar el enrutamiento de comandos para un sistema de domótica controlado por voz. El sistema cuenta con un catálogo cerrado de 8 intenciones predefinidas ('EncenderLuz', 'BajarPersiana', etc.) y se requiere que la clasificación opere con una latencia inferior a 40 milisegundos y con coste mínimo por petición. ¿Cuál es el servicio de Azure AI más adecuado para este escenario?

- **A)** Conversational Language Understanding (CLU) desplegado en Azure AI Language.
- **B)** Desplegar un modelo GPT-4o en Azure OpenAI en modo PTU.
- **C)** Azure AI Search con re-ranking semántico L2.
- **D)** Azure AI Document Intelligence con modelo prebuilt-layout.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: A**

**Justificación Técnica Oficial:**
Conversational Language Understanding (CLU) está concebido específicamente para clasificación determinista de intenciones y extracción de entidades en dominios cerrados con expresiones acotadas. Ofrece latencias ultrabajas (<40ms), ejecución eficiente y coste sustancialmente menor que el consumo de tokens de modelos fundacionales LLM.

**Análisis de Trampas en los Distractores:**
Un modelo GPT-4o con PTU resultaría desproporcionadamente caro y sobredimensionado para una clasificación simple de 8 comandos. Azure AI Search es un motor de recuperación de documentos, no un clasificador de intenciones conversacionales en tiempo real. Document Intelligence procesa documentos PDF y formularios escaneados, no comandos de voz domóticos.

</details>

---

### Pregunta 39 [Completar Código con Cuadros Desplegables]

Un desarrollador consulta un modelo entrenado en Conversational Language Understanding (CLU) con Python mediante `azure.ai.language.conversations`. Completa los huecos para configurar el payload de la tarea conversacional.

```python
from azure.ai.language.conversations import ConversationAnalysisClient
from azure.core.credentials import AzureKeyCredential

client = ConversationAnalysisClient(endpoint=endpoint, credential=AzureKeyCredential(key))

task_payload = {
    'kind': [ Cuadro 1 ],
    'analysisInput': {
        'conversationItem': {
            'id': '1',
            'participantId': 'user',
            'text': 'Enciende el aire acondicionado a 21 grados'
        }
    },
    'parameters': {
        'projectName': 'DomoticaCasa',
        'deploymentName': [ Cuadro 2 ]
    }
}

resultado = client.analyze_conversation(task=task_payload)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `'CLU'` • `'IntentExtraction'` • `'Conversation'` • `'TextClassification'` |
| **Cuadro 2** | `'produccion'` • `'v1.0'` • `'latest'` • `'active_model'` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `'Conversation'`
- **Cuadro 2**: `'produccion'`

**Justificación Técnica Oficial:**
En la API de Azure AI Language Conversations: 1) El valor obligatorio para la clave `'kind'` al consultar modelos de CLU es `'Conversation'`. 2) En `'parameters'`, la propiedad `'deploymentName'` recibe el nombre asignado al despliegue del proyecto (por ejemplo, `'produccion'`).

**Desglose de Opciones Incorrectas:**
`'CLU'` o `'IntentExtraction'` no son valores de discriminador válidos en el esquema polimórfico de la API de análisis conversacional.

</details>

---

### Pregunta 40 [Selección Múltiple (Elegir 2 respuestas)]

Una plataforma de atención al cliente necesita generar resúmenes automáticos de conversaciones largas entre clientes y agentes. Se requiere capturar tanto los problemas planteados como la resolución acordada, preservando la atribución de cada turno de diálogo. ¿Cuáles DOS características de Azure AI Language y Azure AI Speech deben implementarse? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Azure AI Speech Batch Transcription con habilitación de diarización de oradores (Diarization) para etiquetar quién habló en cada momento.
- [ ] **B)** La característica de Conversational Summarization de Azure AI Language configurando aspectos como 'issue' y 'resolution'.
- [ ] **C)** Azure AI Custom Vision con clasificación multicontorno.
- [ ] **D)** Azure AI Face API con análisis de sonrisa en las ondas de sonido.
- [ ] **E)** Desactivar la detección de idioma y procesar todo como código ASCII puro.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: A, B**

**Justificación Técnica Oficial:**
Para analítica de llamadas de atención al cliente: 1) La diarización de oradores en Azure AI Speech separa y etiqueta los turnos del agente y del cliente (`Speaker 1`, `Speaker 2`). 2) La característica `Conversational Summarization` en Azure AI Language está específicamente entrenada para extraer aspectos estructurados como el problema (*issue*), la resolución (*resolution*) y el contexto general de diálogos multi-interlocutor.

**Análisis de Trampas en los Distractores:**
Custom Vision y Face API procesan imágenes y rostros de vídeo, sin aplicación al análisis de texto y audio de llamadas. Procesar como código ASCII destruye acentos y caracteres multilingües sin aportar valor analítico.

</details>

---

### Pregunta 41 [Completar Código con Cuadros Desplegables]

Un desarrollador implementa un cliente de síntesis de voz con Azure AI Speech en Python para generar un archivo de audio WAV a partir de un texto en SSML. Completa los huecos para configurar la salida hacia archivo y sintetizar el SSML de forma asíncrona.

```python
import azure.cognitiveservices.speech as speechsdk

audio_config = speechsdk.audio.[ Cuadro 1 ](
    filename='salida_audio.wav'
)

synthesizer = speechsdk.[ Cuadro 2 ](
    speech_config=speech_config,
    audio_config=audio_config
)

resultado = synthesizer.[ Cuadro 3 ](ssml_content).get()
if resultado.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
    print('Audio generado con exito')
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `AudioOutputConfig` • `AudioConfig` • `FileOutputConfig` • `AudioDestination` |
| **Cuadro 2** | `VoiceGenerator` • `TextToSpeechClient` • `SpeechSynthesizer` • `SpeechAudioEmitter` |
| **Cuadro 3** | `speak_ssml_async` • `synthesize_ssml` • `render_ssml_async` • `generate_audio_ssml` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `AudioOutputConfig`
- **Cuadro 2**: `SpeechSynthesizer`
- **Cuadro 3**: `speak_ssml_async`

**Justificación Técnica Oficial:**
En Azure AI Speech SDK: 1) La configuración de destino de audio para salida a fichero se genera con `speechsdk.audio.AudioOutputConfig(filename=...)`. 2) La clase de síntesis es `SpeechSynthesizer`. 3) El método para sintetizar cadenas con marcado SSML es `speak_ssml_async()`.

**Desglose de Opciones Incorrectas:**
`AudioConfig` sin prefijo Output suele usarse para entrada de micrófono o entrada de fichero en reconocedores (`AudioConfig(filename=...)`). Para salida de síntesis, la factoría es `AudioOutputConfig`. `VoiceGenerator` no existe en el SDK. `synthesize_ssml` no es el método oficial; la API utiliza la convención `speak_ssml_async()`.

</details>

---


---

# Dominio 5: Implementar soluciones de visión, minería de conocimiento y extracción de información

### Pregunta 42 [Selección Única Compleja]

Una plataforma inmobiliaria procesa cientos de miles de imágenes de propiedades. Se requiere indexar las imágenes para permitir búsquedas del tipo 'cocina rústica con isla central de madera' tanto a través de descripciones textuales como subiendo fotografías similares, logrando una representación semántica compartida de 1024 dimensiones. ¿Qué API y modelo de Azure AI Vision 4.0 debe utilizarse para vectorizar imágenes y texto en el mismo espacio vectorial?

- **A)** El modelo de OCR Read de Document Intelligence.
- **B)** El modelo de clasificación binaria de Custom Vision.
- **C)** La API de Multimodal Embeddings de Azure AI Vision 4.0 (modelo de vectorización multimodal).
- **D)** El modelo text-embedding-3-small de Azure OpenAI pasando la URL de la imagen.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: C**

**Justificación Técnica Oficial:**
Azure AI Vision 4.0 incorpora la API de Embeddings Multimodales (basada en Florence). Genera vectores densos (normalmente de 1024 dimensiones) tanto a partir de imágenes como de texto dentro del mismo espacio latente, lo que permite comparar directamente un vector de consulta de texto contra los vectores de las imágenes en un índice de búsqueda.

**Análisis de Trampas en los Distractores:**
Read API extrae texto impreso o manuscrito presente físicamente en la imagen (OCR), pero no genera embeddings semánticos de la escena visual. Custom Vision predice etiquetas de clasificación categórica discreta, no vectores continuos densos para búsqueda semántica. `text-embedding-3-small` es un modelo puramente textual que no procesa imágenes binarias ni píxeles.

</details>

---

### Pregunta 43 [Completar Código con Cuadros Desplegables]

Un desarrollador crea un analizador multimodal en Azure Content Understanding en Python para procesar vídeos de seguridad y extraer automáticamente incidencias en un esquema estructurado. Completa los huecos para definir el escenario de vídeo y desplegar el analizador.

```python
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.identity import DefaultAzureCredential

client = ContentUnderstandingClient(endpoint=endpoint, credential=DefaultAzureCredential())

analizador_config = {
    'description': 'Analizador de incidencias en camaras de seguridad',
    'scenario': [ Cuadro 1 ],
    'fieldSchema': {
        'fields': {
            'TipoIncidencia': {'type': 'string'},
            'TimestampInicio': {'type': 'string'},
            'NivelPeligro': {'type': 'integer'}
        }
    }
}

poller = client.[ Cuadro 2 ](
    analyzer_id='seguridad-video',
    analyzer=analizador_config
)
resultado = poller.[ Cuadro 3 ]()
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `'multimodal_stream'` • `'frames_sequence'` • `'video'` • `'cctv'` |
| **Cuadro 2** | `begin_create_analyzer` • `deploy_analyzer_async` • `start_analyzer_creation` • `register_schema` |
| **Cuadro 3** | `wait` • `get_status` • `result` • `fetch` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `'video'`
- **Cuadro 2**: `begin_create_analyzer`
- **Cuadro 3**: `result`

**Justificación Técnica Oficial:**
En Azure Content Understanding: 1) El valor admitido para procesar vídeo es formalmente `'video'`. 2) El método para crear el analizador de forma asíncrona es `begin_create_analyzer()`. 3) Para bloquear y recoger la confirmación de despliegue del objeto poller se invoca `.result()`.

**Desglose de Opciones Incorrectas:**
`multimodal_stream` y `frames_sequence` son términos ficticios no admitidos en la propiedad `scenario`. `deploy_analyzer_async` no existe en la API.

</details>

---

### Pregunta 44 [Selección Múltiple (Elegir 3 respuestas)]

Se diseña un índice en Azure AI Search que debe soportar búsqueda híbrida combinando texto completo, vectores y re-ranking semántico. ¿Cuáles TRES componentes deben definirse en el índice y en la consulta para habilitar este pipeline completo? (Selecciona TRES opciones).

> **Instrucción**: Selecciona exactamente **3** respuestas correctas.

- [ ] **A)** Definir un campo de tipo Collection(Edm.Single) con dimensiones y un perfil de búsqueda vectorial (VectorSearchProfile) en el índice.
- [ ] **B)** Deshabilitar la tokenización de texto y forzar el cálculo de hashes SHA-256 en cada documento.
- [ ] **C)** Definir una configuración semántica (SemanticConfiguration) en el índice que especifique los campos de título, contenido y palabras clave para el ranker semántico L2.
- [ ] **D)** Configurar una clave simétrica WEP de 64 bits en el clúster de búsqueda.
- [ ] **E)** Ejecutar la consulta configurando query_type=QueryType.SEMANTIC, enviando tanto search_text como el parámetro vector_queries.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: A, C, E**

**Justificación Técnica Oficial:**
Para un pipeline híbrido con re-ranking semántico en Azure AI Search: 1) El campo vectorial debe ser de tipo `Collection(Edm.Single)` con su vectorizer/perfil asociado. 2) En el índice se declara una `SemanticConfiguration` para indicar al modelo de lenguaje qué campos analizar como título y cuerpo. 3) En la consulta se pasa texto clásico (`search_text`) junto a vectores (`vector_queries`), activando `query_type=QueryType.SEMANTIC`.

**Análisis de Trampas en los Distractores:**
Hashes SHA-256 no permiten la búsqueda por similitud textual ni semántica. WEP es un protocolo de cifrado inalámbrico obsoleto e irrelevante en servicios cloud de Azure.

</details>

---

### Pregunta 45 [Selección Única Compleja]

Un desarrollador indexa vectores de embeddings en Azure AI Search utilizando el algoritmo HNSW. Se requiere optimizar la configuración para obtener la máxima velocidad de búsqueda en tiempo de consulta (baja latencia) asumiendo un ligero incremento en el tiempo de construcción inicial del índice. ¿Cuál de las siguientes combinaciones de parámetros HNSW logra este objetivo?

- **A)** Reducir ef_construction a 10 y configurar ef_search a 2000.
- **B)** Configurar el parámetro m=1 y desactivar la métrica de distancia.
- **C)** Eliminar el campo vectorial y realizar búsquedas secuenciales con filtros OData.
- **D)** Incrementar ef_construction (por ejemplo, a 400) para construir un grafo más denso y mantener ef_search en un valor moderado (por ejemplo, 100).

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: D**

**Justificación Técnica Oficial:**
En el algoritmo HNSW: `ef_construction` controla el tamaño de la lista de candidatos durante la fase de indexación. Un valor mayor construye un grafo navegable de mayor calidad y mejor conectividad. Esto permite que en tiempo de consulta se puedan utilizar valores más contenidos de `ef_search`, logrando búsquedas notablemente más rápidas con excelente exhaustividad (recall).

**Análisis de Trampas en los Distractores:**
Un `ef_construction` muy bajo (10) construye un grafo desconectado y pobre que requerirá un `ef_search` altísimo en consulta, disparando la latencia. Un parámetro `m=1` impide la creación de enlaces navegables multinivel y arruina la estructura HNSW. Eliminar vectores descarta la búsqueda vectorial.

</details>

---

### Pregunta 46 [Completar Código con Cuadros Desplegables]

Un desarrollador implementa una búsqueda híbrida con Azure AI Search en Python. Completa los huecos para instanciar la consulta vectorial y ejecutar la búsqueda híbrida con re-ranking semántico.

```python
from azure.search.documents import SearchClient
from azure.search.documents.models import [ Cuadro 1 ], QueryType
from azure.core.credentials import AzureKeyCredential

client = SearchClient(endpoint=endpoint, index_name='indice-legal', credential=AzureKeyCredential(key))

consulta_vectorial = [ Cuadro 1 ](
    vector=embedding_query,
    [ Cuadro 2 ]=5,
    fields='vector_contenido'
)

resultados = client.search(
    search_text='clausula de rescision anticipada',
    vector_queries=[consulta_vectorial],
    query_type=[ Cuadro 3 ],
    semantic_configuration_name='mi-config-semantica'
)
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `VectorQuery` • `EmbeddingQuery` • `VectorSearchCriteria` • `VectorizedQuery` |
| **Cuadro 2** | `top_k` • `k_nearest_neighbors` • `limit` • `k_neighbors` |
| **Cuadro 3** | `QueryType.HYBRID` • `QueryType.FULL` • `QueryType.VECTOR` • `QueryType.SEMANTIC` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `VectorizedQuery`
- **Cuadro 2**: `k_nearest_neighbors`
- **Cuadro 3**: `QueryType.SEMANTIC`

**Justificación Técnica Oficial:**
En el SDK `azure-search-documents`: 1) La clase para una consulta con vector ya precalculado es `VectorizedQuery`. 2) El parámetro que especifica la cantidad de vecinos más cercanos a recuperar es `k_nearest_neighbors`. 3) Para activar el re-ranker semántico L2 sobre los resultados de la búsqueda híbrida, se utiliza `query_type=QueryType.SEMANTIC`.

**Desglose de Opciones Incorrectas:**
`VectorQuery` es una clase base abstracta, no la clase concreta invocable para vectores computados. `top_k` no es el nombre del argumento en este SDK. `QueryType.HYBRID` no existe en la enumeración `QueryType`; la búsqueda híbrida se activa automáticamente al pasar conjuntamente `search_text` y `vector_queries`.

</details>

---

### Pregunta 47 [Selección Múltiple (Elegir 2 respuestas)]

Una gestoría requiere procesar formularios fiscales estadounidenses W-2 y facturas de compras internacionales mediante Azure AI Document Intelligence. ¿Cuáles DOS afirmaciones son correctas respecto al uso de modelos preconstruidos en este escenario? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Los modelos preconstruidos exigen que el desarrollador recopile y etiquete manualmente 500 ejemplos antes de poder procesar la primera factura.
- [ ] **B)** El modelo precompilado 'prebuilt-tax.us.w2' está optimizado específicamente para extraer campos tributarios como ingresos brutos, retenciones fiscales federales y datos del empleador.
- [ ] **C)** El modelo 'prebuilt-read' extrae automáticamente el importe total y la fecha de vencimiento en pares clave-valor estructurados.
- [ ] **D)** El modelo precompilado 'prebuilt-invoice' extrae de forma estructurada campos comunes de facturación como importe total, IVA, fecha de vencimiento y detalles de líneas de factura.
- [ ] **E)** El modelo 'prebuilt-tax.us.w2' solo procesa archivos binarios si se transmiten codificados en audio Morse.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: B, D**

**Justificación Técnica Oficial:**
En Azure AI Document Intelligence: 1) `prebuilt-tax.us.w2` es el modelo preentrenado especializado en formularios impositivos W-2. 2) `prebuilt-invoice` es el modelo preentrenado estándar para extraer campos clave y tablas de líneas de detalle en facturas de proveedores internacionales sin necesidad de entrenamiento manual.

**Análisis de Trampas en los Distractores:**
Los modelos preconstruidos están listos para usar de inmediato y no requieren que el usuario etiquete ejemplos previos. `prebuilt-read` extrae texto plano y bloques de OCR, pero no extrae entidades clave-valor semánticas como totales o fechas de vencimiento. La codificación en Morse carece de sentido.

</details>

---

### Pregunta 48 [Selección Única Compleja]

Una aseguradora dispone de 25 modelos personalizados de extracción entrenados en Document Intelligence para diferentes tipos de pólizas de seguro. Se requiere que el sistema acepte cualquier documento escaneado y lo procese automáticamente con el modelo idóneo mediante un único identificador de modelo unificado en la llamada a la API. ¿Qué funcionalidad de Document Intelligence permite agrupar múltiples modelos bajo un solo identificador?

- **A)** SplitSkill Pipeline
- **B)** Composed Model (Modelo Compuesto)
- **C)** PhraseListGrammar
- **D)** Azure AI Search Indexer

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuesta Correcta: B**

**Justificación Técnica Oficial:**
Un `Composed Model` (Modelo Compuesto) en Azure AI Document Intelligence permite ensamblar una colección de hasta 100 modelos personalizados bajo un único `modelId`. Cuando se envía un documento al modelo compuesto, este clasifica primero la tipología del documento y selecciona automáticamente el modelo más preciso para ejecutar la extracción.

**Análisis de Trampas en los Distractores:**
SplitSkill es una habilidad cognitiva de enriquecimiento en Azure AI Search para segmentar texto en párrafos o chunks. PhraseListGrammar es una característica de reconocimiento de voz de Azure AI Speech. Un indexador de Azure AI Search sincroniza datos entre almacenes y un índice de búsqueda, sin capacidad de composición de modelos de OCR.

</details>

---

### Pregunta 49 [Completar Código con Cuadros Desplegables]

Un desarrollador invoca el modelo `prebuilt-layout` en Python con `azure.ai.documentintelligence` para extraer la estructura de tablas y casillas de selección de un formulario médico. Completa los huecos para configurar la llamada y recorrer las tablas extraídas.

```python
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import [ Cuadro 1 ]
from azure.core.credentials import AzureKeyCredential

client = DocumentIntelligenceClient(endpoint=endpoint, credential=AzureKeyCredential(key))

with open('formulario_medico.pdf', 'rb') as f:
    poller = client.[ Cuadro 2 ](
        model_id='prebuilt-layout',
        analyze_request=[ Cuadro 1 ](bytes_source=f.read())
    )

resultado = poller.result()
for tabla in resultado.[ Cuadro 3 ]:
    print(f'Tabla con {tabla.row_count} filas y {tabla.column_count} columnas')
```

**Opciones disponibles para cada cuadro desplegable:**

| Cuadro Desplegable | Opciones Disponibles |
| :--- | :--- |
| **Cuadro 1** | `AnalyzeDocumentRequest` • `DocumentAnalysisOptions` • `ExtractLayoutPayload` • `FormLayoutRequest` |
| **Cuadro 2** | `analyze_document_sync` • `start_document_extraction` • `begin_analyze_document` • `extract_layout` |
| **Cuadro 3** | `tables` • `tabular_data` • `grid_elements` • `matrices` |

<details><summary><b>Ver Respuestas Oficiales y Justificación Técnica</b></summary>

**Valores Correctos para los Cuadros:**

- **Cuadro 1**: `AnalyzeDocumentRequest`
- **Cuadro 2**: `begin_analyze_document`
- **Cuadro 3**: `tables`

**Justificación Técnica Oficial:**
En el SDK `azure-ai-documentintelligence`: 1) La clase para enviar el documento en bytes o URL es `AnalyzeDocumentRequest`. 2) El método del cliente para iniciar el análisis es `begin_analyze_document()`. 3) Las tablas detectadas en la estructura documental se exponen en la propiedad `.tables` de `AnalyzeResult`.

**Desglose de Opciones Incorrectas:**
`DocumentAnalysisOptions` y `ExtractLayoutPayload` no son clases de la biblioteca oficial. `extract_layout` no es un método de `DocumentIntelligenceClient`. `tabular_data` o `grid_elements` son nombres apócrifos no conformes con la API.

</details>

---

### Pregunta 50 [Selección Múltiple (Elegir 2 respuestas)]

Se implementa una solución de Security Trimming en Azure AI Search para un índice que contiene documentos clasificados por nivel de confidencialidad y departamentos de la empresa. Para asegurar que las búsquedas vectoriales devuelvan exactamente el número de resultados solicitado (k=10) sin que los documentos restringidos dejen huecos vacíos en la respuesta, ¿cuáles DOS pautas de diseño deben aplicarse? (Selecciona DOS opciones).

> **Instrucción**: Selecciona exactamente **2** respuestas correctas.

- [ ] **A)** Configurar el modo de filtrado vectorial en 'preFilter' (vectorFilterMode='preFilter') en la consulta.
- [ ] **B)** Configurar vectorFilterMode='postFilter' para evaluar la seguridad exclusivamente en la aplicación cliente.
- [ ] **C)** Definir un campo de tipo Collection(Edm.String) en el índice con filterable=true para almacenar los identificadores de seguridad (Security Identifiers / SIDs) o grupos autorizados.
- [ ] **D)** Desactivar el cortafuegos de Azure AI Search y hacer el índice accesible anónimamente a cualquier usuario.
- [ ] **E)** Utilizar exclusivamente contraseñas de texto plano compartidas entre todos los empleados.

<details><summary><b>Ver Respuesta Oficial y Justificación Técnica</b></summary>

**Respuestas Correctas: A, C**

**Justificación Técnica Oficial:**
Para un Security Trimming robusto en Azure AI Search: 1) `vectorFilterMode='preFilter'` evalúa el filtro de seguridad antes de navegar el grafo HNSW de vectores, asegurando que todos los candidatos examinados y devueltos en el top-K sean legítimamente accesibles para el usuario solicitante. 2) El índice almacena los SIDs o nombres de grupos en un campo `Collection(Edm.String)` con `filterable=true` sobre el que se aplica el filtro `$filter=authorized_groups/any(...)`.

**Análisis de Trampas en los Distractores:**
`postFilter` evalúa la búsqueda vectorial globalmente antes de aplicar el filtro de seguridad; si varios de los 10 mejores resultados pertenecen a otros usuarios, se descartan a posteriori, devolviendo menos de los 10 resultados solicitados (degradación severa de recall). Desactivar el cortafuegos o compartir contraseñas son vulneraciones críticas de seguridad.

</details>

---

