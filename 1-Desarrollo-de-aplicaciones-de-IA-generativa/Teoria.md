# Módulo 1: Desarrollo de aplicaciones de IA generativa

Esta sección resume los conceptos teóricos clave de la IA Generativa enfocados en el examen AI-103, centrados en el servicio Azure OpenAI.

## 1. Fundamentos de la IA Generativa
A diferencia de la IA tradicional (enfocada en clasificar o predecir), la **IA generativa** puede crear nuevo contenido (texto, código, imágenes) aprendiendo patrones de grandes conjuntos de datos (Large Language Models - LLMs).
- **Casos de uso:** Generación de texto, resumen de documentos, traducción, escritura de código (Copilots).

## 2. Azure OpenAI Service
Es un servicio gestionado en Azure que ofrece acceso a los modelos de OpenAI (GPT-4, GPT-3.5, Embeddings, DALL-E) pero con la **seguridad, privacidad y escalabilidad** a nivel empresarial de Microsoft.
- **Privacidad:** Tus datos y prompts NO se usan para entrenar los modelos públicos de OpenAI.
- **Recursos necesarios:** Para usarlo, debes aprovisionar un recurso de "Azure OpenAI" en el portal de Azure y luego realizar un *Deployment* (implementación) de un modelo específico.

## 3. Conceptos Clave: Prompts y Tokens
- **Prompt:** El texto de entrada que le das al modelo. El diseño efectivo de estas instrucciones se llama *Prompt Engineering*.
- **Tokens:** Los modelos no procesan palabras enteras, sino fragmentos llamados tokens. (Aproximadamente 1 token = 4 caracteres en inglés).
  - *Límites:* Cada modelo tiene un límite máximo de tokens por petición (context window).
  - *Facturación:* En Azure OpenAI, pagas por el número de tokens enviados (prompt) y generados (completion).

## 4. Parámetros de Generación
Al consumir la API, puedes ajustar el comportamiento del modelo:
- **Temperature (Temperatura):** Controla la aleatoriedad. `0` = Respuestas muy deterministas y predecibles. `1` = Mayor creatividad y variación.
- **Top_p:** Similar a la temperatura, controla la probabilidad acumulada de las palabras a elegir. (Recomendación para el examen: modifica `Temperature` o `Top_p`, pero no ambos a la vez).
- **Max_tokens:** Límite máximo de tokens que el modelo puede generar en su respuesta.

## 5. Integración y SDK
Para conectar tus aplicaciones (Python/C#) a Azure OpenAI necesitas:
1. **Endpoint:** La URL de tu recurso en Azure.
2. **Key / Entra ID:** Clave de suscripción o autenticación basada en roles (RBAC) con Microsoft Entra ID (recomendado por seguridad).
3. **Deployment Name:** El nombre que le diste a la implementación del modelo (no confundir con el nombre base del modelo).

*Siguiente paso recomendado: Realizar el laboratorio de invocación de la API de Azure OpenAI con Python/C#.*
