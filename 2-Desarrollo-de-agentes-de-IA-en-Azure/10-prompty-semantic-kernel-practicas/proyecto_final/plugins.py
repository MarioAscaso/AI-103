import requests
from semantic_kernel.functions import kernel_function

class HerramientasGlobalesPlugin:
    
    @kernel_function(
        name="obtener_datos_pais",
        description="Obtiene información general sobre un país (capital, población, moneda)."
    )
    def obtener_datos_pais(self, pais: str) -> str:
        print(f"\n  [Plugin: Países] Buscando datos de '{pais}'...")
        try:
            url = f"https://restcountries.com/v3.1/name/{pais}?fullText=false"
            resp = requests.get(url)
            if resp.status_code != 200:
                return f"No encontré información sobre el país {pais}."
                
            data = resp.json()[0]
            capital = data.get("capital", ["Desconocida"])[0]
            poblacion = data.get("population", 0)
            
            # Extraer la primera moneda (si existe)
            currencies = data.get("currencies", {})
            moneda = list(currencies.keys())[0] if currencies else "Desconocida"
            
            resultado = f"El país {pais} tiene como capital {capital}. Su población es de {poblacion} habitantes y su moneda oficial es {moneda}."
            print(f"  [Plugin: Países] Resultado: Capital={capital}, Moneda={moneda}")
            return resultado
        except Exception as e:
            return f"Error al consultar el país: {e}"


    @kernel_function(
        name="obtener_clima",
        description="Obtiene el clima actual y la temperatura de una ciudad específica."
    )
    def obtener_clima(self, ciudad: str) -> str:
        print(f"\n  [Plugin: Clima] Consultando el cielo de '{ciudad}'...")
        try:
            # 1. Geocoding
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={ciudad}&count=1&language=es&format=json"
            geo_resp = requests.get(geo_url).json()
            
            if "results" not in geo_resp:
                return f"No encontré la ciudad {ciudad} en el mapa."
                
            lat = geo_resp["results"][0]["latitude"]
            lon = geo_resp["results"][0]["longitude"]
            
            # 2. Clima
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
            weather_resp = requests.get(weather_url).json()
            
            temp = weather_resp.get("current_weather", {}).get("temperature", "Desconocida")
            
            print(f"  [Plugin: Clima] Resultado: {temp}°C en {ciudad}")
            return f"La temperatura actual en {ciudad} es de {temp}°C."
        except Exception as e:
            return f"Error al consultar el clima: {e}"


    @kernel_function(
        name="convertir_divisas",
        description="Convierte una cantidad de dinero de una moneda a otra. IMPORTANTE: Usa los códigos de moneda ISO de 3 letras (ej. USD, EUR, JPY)."
    )
    def convertir_divisas(self, cantidad: float, de_moneda: str, a_moneda: str) -> str:
        de_moneda = de_moneda.upper()
        a_moneda = a_moneda.upper()
        print(f"\n  [Plugin: Finanzas] Convirtiendo {cantidad} {de_moneda} a {a_moneda}...")
        
        try:
            url = f"https://api.frankfurter.app/latest?amount={cantidad}&from={de_moneda}&to={a_moneda}"
            resp = requests.get(url)
            if resp.status_code != 200:
                return f"No pude convertir de {de_moneda} a {a_moneda}. Verifica que sean códigos válidos."
                
            resultado_valor = resp.json().get("rates", {}).get(a_moneda, "Desconocido")
            print(f"  [Plugin: Finanzas] Resultado: {resultado_valor} {a_moneda}")
            return f"{cantidad} {de_moneda} equivalen a {resultado_valor} {a_moneda} actualmente."
        except Exception as e:
            return f"Error de conversión: {e}"


    @kernel_function(
        name="buscar_pokemon",
        description="Consulta datos de un Pokémon por su nombre. Útil para recomendaciones divertidas."
    )
    def buscar_pokemon(self, nombre: str) -> str:
        nombre_limpio = nombre.lower().strip()
        print(f"\n  [Plugin: Pokedex] Analizando a '{nombre_limpio}'...")
        try:
            url = f"https://pokeapi.co/api/v2/pokemon/{nombre_limpio}"
            resp = requests.get(url)
            if resp.status_code != 200:
                return f"El Pokémon {nombre} no existe en la Pokedex."
                
            data = resp.json()
            tipos = [t["type"]["name"] for t in data["types"]]
            peso = data["weight"] / 10  # PokeAPI devuelve en hectogramos
            
            resultado = f"El Pokémon {nombre} es de tipo {', '.join(tipos)} y pesa {peso} kg."
            print(f"  [Plugin: Pokedex] Resultado: Tipos={tipos}")
            return resultado
        except Exception as e:
            return f"Error en la Pokedex: {e}"
