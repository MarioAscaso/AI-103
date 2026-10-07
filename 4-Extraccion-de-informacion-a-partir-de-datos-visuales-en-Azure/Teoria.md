# Módulo 4: Extracción de información a partir de datos visuales en Azure

Este módulo cubre el análisis de imágenes, video y la digitalización de documentos utilizando **Azure AI Vision** y **Document Intelligence**.

## 1. Azure AI Vision (Análisis de imágenes)
Servicio para extraer información rica de imágenes y videos. Sus capacidades evaluables son:
- **Análisis de imágenes:** Devuelve etiquetas (tags) sobre objetos detectados, categorías, descripciones legibles por humanos y detecta contenido para adultos/ofensivo.
- **Detección de objetos:** Devuelve cuadros delimitadores (bounding boxes) indicando exactamente dónde se encuentra un objeto en la imagen.
- **Análisis espacial y facial:** Detección de rostros, atributos y seguimiento de personas en video para análisis de tiendas o seguridad (requiere aprobaciones especiales en Azure por políticas de Responsible AI).

## 2. Reconocimiento Óptico de Caracteres (OCR)
La API de lectura (Read API) extrae texto impreso y manuscrito de imágenes y PDFs.
- Es altamente escalable y asíncrona (se envía la imagen en una petición, se recibe una URL, y se hace *polling* a esa URL para obtener el resultado final).
- Retorna el texto agrupado por páginas, líneas y palabras individuales, incluyendo sus coordenadas geométricas.

## 3. Azure AI Document Intelligence
*(Anteriormente Form Recognizer)*. Es la evolución del OCR. No solo lee el texto, sino que **entiende la estructura, los pares clave-valor y las tablas** dentro de un documento comercial.

### Tipos de modelos:
1. **Modelos precompilados (Prebuilt):** Azure ya los entrenó para documentos comunes.
   - *Invoice:* Extrae el total, nombre del proveedor, fecha de la factura.
   - *Receipt:* Tickets de compra (comercios, restaurantes).
   - *ID Document:* Pasaportes, licencias de conducir.
   - *W-2 / Health Insurance Card:* (Enfocados al mercado de EE. UU.).
2. **Modelos personalizados (Custom):** Entrenados con tus propios datos cuando tus formularios tienen un formato específico y único (requiere etiquetar manualmente al menos 5 documentos de muestra).

## 4. Búsqueda visual (Vector Search y Embeddings de Imagen)
La nueva versión (Vision 4.0 / Florence) permite transformar imágenes en **Embeddings** (vectores matemáticos). 
- Esto habilita la **Búsqueda multimodal**: Puedes buscar una imagen utilizando texto descriptivo o buscar imágenes similares a otra imagen, comparando la cercanía de sus vectores, ideal para e-commerce o catálogos grandes.
