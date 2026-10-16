# Temario Oficial: Certificación AI-103
*Azure AI Apps and Agents Developer Associate*

Este documento detalla todas las habilidades y conocimientos evaluados en el examen AI-103. Microsoft actualiza periódicamente los porcentajes, pero la estructura central se divide en estos dominios:

## 1. Planificar y gestionar una solución Azure AI (25–30%)
Este dominio evalúa tu capacidad para tomar decisiones arquitectónicas, seleccionar servicios y asegurar tu entorno.

*   **Selección de Modelos y Servicios:**
    *   Elegir entre modelos de lenguaje grande (LLMs), modelos pequeños (SLMs como Phi) y modelos multimodales.
    *   Determinar cuándo usar Azure OpenAI vs. otros servicios cognitivos estándar.
    *   Identificar las capacidades de Microsoft Foundry (Azure AI Studio).
*   **Seguridad, Identidad y Redes:**
    *   Implementar autenticación segura usando Microsoft Entra ID (ej. `DefaultAzureCredential`).
    *   Configurar el Control de Acceso Basado en Roles (RBAC), incluyendo roles como *Cognitive Services OpenAI User*.
    *   Configurar redes virtuales y endpoints privados para aislar los recursos de IA.
*   **Despliegue y Monitorización (Ops):**
    *   Desplegar aplicaciones desde Azure AI Studio / Foundry.
    *   Monitorizar el consumo de tokens, cuotas y costes.
    *   Configurar logs, tracing y observabilidad utilizando Azure Monitor y Application Insights.

## 2. Implementar IA Generativa y soluciones con Agentes (30–35%)
Este es el núcleo de la certificación: crear aplicaciones modernas que "razonen" sobre datos empresariales.

*   **Generación Aumentada por Recuperación (RAG):**
    *   Estrategias de vectorización (Embeddings) de texto e imágenes.
    *   Estrategias de fragmentación de documentos (Chunking).
    *   Implementar índices vectoriales utilizando Azure AI Search.
    *   Búsqueda semántica, búsqueda de palabras clave y búsqueda híbrida.
*   **Aplicaciones Generativas:**
    *   Diseñar prompts eficientes (Prompt Engineering) y System Prompts.
    *   Ajustar hiperparámetros (Temperature, Top_p, Max Tokens).
*   **Implementación de Agentes (Agentic Workflows):**
    *   Configurar llamadas a funciones (Function Calling / Tool Use) para permitir al modelo ejecutar código.
    *   Gestionar el historial y la memoria de las conversaciones del agente.
    *   Comprender patrones de orquestación multi-agente usando frameworks (ej. Semantic Kernel, Prompty o Autogen).

## 3. Implementar IA Responsable (15–20%)
Microsoft pone especial énfasis en asegurar que las aplicaciones de IA sean éticas y seguras.

*   **Filtros de Seguridad (Content Safety):**
    *   Configurar y aplicar Azure AI Content Safety para detectar y bloquear discursos de odio, violencia, contenido sexual y autolesiones.
    *   Mitigar vulnerabilidades como inyecciones de prompt (Jailbreaks).
*   **Evaluación de Modelos:**
    *   Medir métricas de calidad como la precisión de las respuestas, relevancia y detección de alucinaciones (Groundedness).

## 4. Implementar soluciones específicas de IA (10–15%)
Integración de los servicios "pre-entrenados" tradicionales de Azure (antiguos Cognitive Services).

*   **Computer Vision (Visión por ordenador):**
    *   Análisis de imágenes y extracción de características.
    *   Reconocimiento Óptico de Caracteres (OCR espacial y de texto manuscrito).
*   **Document Intelligence:**
    *   Procesar formularios complejos, facturas y recibos para extraer esquemas en JSON.
*   **Análisis de Texto (Text Analytics):**
    *   Clasificación de textos, análisis de sentimiento y resumen de documentos.
    *   Detección de Información Personal Identificable (PII) para anonimización de datos.

---
*Nota: Este temario es una representación estructurada basada en los objetivos oficiales (Skills Measured) de Microsoft. Se recomienda tener siempre a mano la documentación técnica de Microsoft Learn para estos puntos.*
