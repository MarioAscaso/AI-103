# Módulo 2: Desarrollo de agentes de IA en Azure

Este módulo cubre la arquitectura, creación y orquestación de Agentes de IA utilizando las herramientas de Azure (como Microsoft AI Foundry y Semantic Kernel).

## 1. ¿Qué es un Agente de IA?
Un agente no solo responde preguntas como un LLM estándar, sino que tiene la capacidad de:
- **Razonar:** Entender la intención del usuario y planificar una serie de pasos.
- **Actuar:** Ejecutar acciones utilizando herramientas (tools) o plugins externos.
- **Recordar:** Mantener el contexto o memoria a través de bases de datos vectoriales.

## 2. Microsoft AI Foundry (antes Azure AI Studio)
Es la plataforma unificada para construir aplicaciones y agentes de IA generativa. Permite:
- Explorar catálogos de modelos (MaaS).
- Probar prompts en el *Playground*.
- Evaluar el rendimiento de las respuestas (métricas de calidad y seguridad).
- Configurar flujos (Prompt flow) para conectar modelos con datos y APIs.

## 3. Conexión de Herramientas (Function Calling / Plugins)
Los LLMs están limitados al conocimiento con el que fueron entrenados. Para que un agente interactúe con el mundo real, se usan **herramientas**.
- **Function Calling (Llamadas a funciones):** Técnica donde se le describe al LLM una función (su nombre, qué hace y qué parámetros necesita). El LLM, en lugar de generar texto, devuelve un JSON estructurado pidiendo a la aplicación que ejecute esa función.
- El ciclo: 
  1) El usuario pide algo. 
  2) El LLM pide usar una herramienta (ej. buscar en BBDD). 
  3) La aplicación ejecuta la herramienta y devuelve el resultado al LLM. 
  4) El LLM genera la respuesta final para el usuario.

## 4. Patrón RAG (Retrieval-Augmented Generation)
Técnica esencial para fundamentar (grounding) las respuestas del modelo en datos propios de tu empresa, evitando alucinaciones.
1. **Retrieval (Recuperación):** El usuario hace una pregunta. Se busca información relevante en un índice (usualmente con **Azure AI Search**).
2. **Augmentation (Aumento):** Se inyecta la información recuperada en el *System Prompt*.
3. **Generation (Generación):** El LLM genera la respuesta basándose estrictamente en el contexto proporcionado.

## 5. Orquestación con Semantic Kernel
SDK open-source de Microsoft para integrar LLMs con lenguajes de programación convencionales (C#, Python). Permite agrupar "prompts" e "habilidades nativas" (código) en un solo flujo o cadena de agentes autónomos.
