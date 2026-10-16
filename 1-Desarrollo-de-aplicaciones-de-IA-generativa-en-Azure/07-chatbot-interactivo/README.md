# Proyecto Chatbot Minimalista - AI-103

Este proyecto contiene estrictamente lo necesario para conectar y ejecutar un modelo de chat utilizando **Azure AI Foundry**. Se ha limpiado de todos los archivos innecesarios para facilitar tu aprendizaje.

## Archivos del Proyecto

* **`.env`**: Archivo que contiene tus variables (el EndPoint y el nombre de tu modelo).
* **`requirements.txt`**: Librerías estrictamente necesarias para el proyecto.
* **`chatbot.py`**: El código fuente principal.

---

## 🧠 Explicación Paso a Paso del Código (`chatbot.py`)

Para entender cómo funciona la conexión con Azure AI, vamos a desgranar las partes clave del código:

### 1. Las Librerías (Imports)
```python
import os
from dotenv import load_dotenv
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
```
* **`os` y `dotenv`**: Permiten leer el archivo oculto `.env` donde guardamos de forma segura nuestras URLs y nombres de modelos sin escribirlos directamente en el código.
* **`OpenAI`**: Es la librería oficial estándar para interactuar con modelos GPT. Aunque nuestro modelo esté alojado en Azure, Microsoft permite usar la librería nativa de OpenAI haciéndola apuntar hacia Azure.
* **`azure.identity`**: Librerías de Microsoft para gestionar la autenticación de forma segura y profesional (sin usar contraseñas quemadas en el código).

### 2. Variables de Entorno
```python
load_dotenv()
azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
model_deployment = os.getenv("MODEL_DEPLOYMENT")
```
El método `load_dotenv()` busca tu archivo `.env` y carga las variables en memoria para que podamos usarlas en nuestro script.

### 3. Autenticación con Entra ID (El paso más importante)
```python
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
```
* **`DefaultAzureCredential()`**: Es una función "mágica" de Azure. Intenta conseguir credenciales probando de múltiples sitios: si estás logueado en VS Code, usará esa cuenta; si usaste `az login` en la consola, usará esa, etc.
* **`get_bearer_token_provider`**: Coge esas credenciales y obtiene un *Token* temporal válido específicamente para el alcance de Azure AI (`https://ai.azure.com/.default`). Esto garantiza que tu app se autentica de forma segura y moderna (Entra ID).

### 4. Inicializar el Cliente
```python
openai_client = OpenAI(
    base_url=azure_openai_endpoint,
    api_key=token_provider
)
```
Aquí "engañamos" a la librería estándar de OpenAI:
* En vez de apuntar a los servidores públicos de OpenAI, le pasamos nuestro **`base_url`** (nuestro Endpoint privado de Azure AI Foundry).
* En lugar de darle una API Key tradicional de OpenAI, le pasamos el **`token_provider`** de Azure que generamos en el paso anterior.

### 5. Mandar Mensajes al Modelo (El Bucle de Chat)
```python
completion = openai_client.chat.completions.create(
    model=model_deployment,
    messages=[
        {"role": "system", "content": "Eres un asistente de IA experto..."},
        {"role": "user", "content": input_text}
    ]
)
```
* **`chat.completions.create`**: Es el comando para generar una respuesta de chat.
* **`messages`**: Es la estructura central. Le pasamos una lista de diccionarios:
  * **`role: system`**: Define el comportamiento, la personalidad y las reglas de la Inteligencia Artificial.
  * **`role: user`**: Es la entrada o pregunta del usuario (lo que tú escribes por consola).
* Finalmente, el resultado se almacena en la variable `completion`, y para imprimir el texto extraemos la respuesta exacta buceando en la estructura de datos que nos devuelve: `completion.choices[0].message.content`.

---

## 🚀 Proceso de Instalación y Ejecución

Sigue estos pasos en tu terminal Estando dentro de la carpeta `chatbot`:

### 1. Crear y Activar un Entorno Virtual (venv)
Es una buena práctica aislar las dependencias de este proyecto.
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Instalar las Dependencias
Con el entorno activado `(.venv)`, instala las librerías necesarias:
```bash
pip install -r requirements.txt
```

### 3. Ejecutar el Chatbot
```bash
python chatbot.py
```
*(Si al ejecutar te da error de credenciales, recuerda ejecutar `az login` en la terminal para iniciar sesión con tu cuenta de Azure).*
