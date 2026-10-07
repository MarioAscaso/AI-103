# Módulo 3: Desarrollo de soluciones de lenguaje con Azure AI

Este módulo se centra en los servicios cognitivos tradicionales de Procesamiento de Lenguaje Natural (NLP) consolidados en **Azure AI Language** y **Azure AI Speech**.

## 1. Azure AI Language
Es el servicio unificado que analiza y procesa texto. Sus capacidades clave para el examen incluyen:

### A. Extracción de información y análisis
- **Reconocimiento de Entidades Nombradas (NER):** Identifica personas, lugares, organizaciones y cantidades en el texto.
- **Extracción de PII:** Detecta Información de Identificación Personal (teléfonos, emails, tarjetas) para poder redactarla/ocultarla.
- **Análisis de sentimientos:** Evalúa si un texto es positivo, negativo o neutro (devuelve puntuaciones entre 0 y 1).
- **Extracción de frases clave:** Identifica los conceptos principales que resumen de qué trata el texto.

### B. Comprensión del lenguaje conversacional (CLU)
*(Reemplaza a LUIS - Language Understanding Intelligent Service)*. Permite crear modelos personalizados que entienden comandos de usuarios.
- **Intención (Intent):** Lo que el usuario quiere hacer (ej. "Reservar_Vuelo").
- **Entidades (Entities):** Los parámetros de la intención (ej. Origen: "Madrid", Destino: "París").

### C. Respuesta a Preguntas (Custom Question Answering)
*(Reemplaza a QnA Maker)*. Permite crear una base de conocimiento a partir de FAQs, manuales o páginas web para que un bot o aplicación responda preguntas de usuarios en lenguaje natural.

## 2. Azure AI Speech
Servicio para integrar capacidades de audio en las aplicaciones.
- **Speech-to-Text (Reconocimiento de voz):** Transcribe audio a texto en tiempo real o en lotes. Útil para subtítulos o comandos de voz.
- **Text-to-Speech (Síntesis de voz):** Convierte texto a audio con voces neuronales que suenan humanas. Permite crear voces personalizadas (Custom Neural Voice).
- **Speech Translation:** Traduce audio en tiempo real de un idioma hablado a otro (ya sea devolviendo texto o audio en el idioma de destino).

## 3. Seguridad y autenticación en Servicios Cognitivos
- Los servicios se acceden mediante **claves (Keys) y un Endpoint**.
- Pueden aprovisionarse de forma individual (ej. crear un recurso de "Language") o como un recurso **Multiservicio (Azure AI Services)**, que usa una única clave y endpoint para acceder a Vision, Language y Speech, facilitando la gestión.
