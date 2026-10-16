import os
from azure.identity import DefaultAzureCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeResult

# Endpoint de tu recurso de Document Intelligence (Cognitive Services)
# Reemplaza esto con la URL de tu recurso en el portal de Azure.
ENDPOINT = "https://ascasomario-doc-intel.cognitiveservices.azure.com/"

def analizar_factura():
    # 1. Autenticación mediante Microsoft Entra ID (Recomendado para el examen AI-103)
    credential = DefaultAzureCredential()
    
    print("Iniciando conexión con Document Intelligence...")
    # 2. Inicializar el cliente
    document_client = DocumentIntelligenceClient(endpoint=ENDPOINT, credential=credential)
    
    # Usaremos una factura de prueba pública de Microsoft
    url_factura = "https://raw.githubusercontent.com/Azure-Samples/cognitive-services-REST-api-samples/master/curl/form-recognizer/sample-invoice.pdf"
    print(f"Analizando documento en: {url_factura}\n")
    
    # 3. Llamar al modelo pre-entrenado para facturas ('prebuilt-invoice')
    # Se usa 'begin_analyze_document' porque es una operación asíncrona de larga duración (LRO)
    poller = document_client.begin_analyze_document(
        model_id="prebuilt-invoice",
        body={"urlSource": url_factura}
    )
    
    # Esperamos el resultado
    result: AnalyzeResult = poller.result()
    
    # 4. Procesar y extraer la información estructurada JSON
    print("--- Resultados Extraídos ---")
    if result.documents:
        for idx, doc in enumerate(result.documents):
            print(f"Documento #{idx+1} | Tipo detectado: {doc.doc_type}")
            
            campos = doc.fields
            
            # Extraer campos clave de forma segura
            if "VendorName" in campos:
                print(f"🏢 Vendedor: {campos['VendorName'].value_string}")
                
            if "CustomerName" in campos:
                print(f"👤 Cliente: {campos['CustomerName'].value_string}")
                
            if "InvoiceDate" in campos:
                print(f"📅 Fecha Factura: {campos['InvoiceDate'].value_date}")
                
            if "InvoiceTotal" in campos:
                total = campos['InvoiceTotal'].value_currency
                print(f"💰 Total a pagar: {total.amount} {total.currency_symbol}")
                
            # Extraer elementos de línea (ítems facturados)
            print("\n📝 Ítems:")
            if "Items" in campos:
                for item in campos['Items'].value_array:
                    item_fields = item.value_object
                    descripcion = item_fields.get("Description")
                    precio = item_fields.get("Amount")
                    
                    desc_str = descripcion.value_string if descripcion else "Sin descripción"
                    precio_str = f"{precio.value_currency.amount} {precio.value_currency.currency_symbol}" if precio else "-"
                    
                    print(f"  - {desc_str}: {precio_str}")
    else:
        print("No se encontraron documentos.")

if __name__ == "__main__":
    # Necesitas instalar la librería: pip install azure-ai-documentintelligence azure-identity
    analizar_factura()
