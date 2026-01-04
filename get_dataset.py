import json
import requests
import os

FILENAME = "codes_dump.json"

# Lista de fuentes (Mirrors) verificados. Si falla uno, prueba el siguiente.
SOURCES = [
    # Fuente 1: Repositorio de mytrile (Clásico, muy completo)
    "https://raw.githubusercontent.com/mytrile/obd-trouble-codes/master/obd-trouble-codes.json",
    # Fuente 2: Repositorio de fabiovila (Formato limpio)
    "https://raw.githubusercontent.com/fabiovila/OBDIICodes/master/codes.json",
    # Fuente 3: Dataset de Anrgct (Backup)
    "https://raw.githubusercontent.com/anrgct/obd-trouble-codes/master/obd-trouble-codes.json"
]

def download_dataset():
    print("🔍 Iniciando búsqueda de bases de datos masivas...")
    
    for url in SOURCES:
        print(f"   Intentando descargar desde: {url} ...")
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                
                # NORMALIZACIÓN DE DATOS (Ingeniería de Datos)
                # Diferentes repositorios tienen diferentes formatos. Aquí los unificamos.
                standardized_list = []
                
                # Caso A: El JSON es un diccionario {"P0101": "Desc", "P0102": "Desc"}
                if isinstance(data, dict):
                    print("   ➜ Detectado formato Diccionario. Convirtiendo a Lista...")
                    for code, desc in data.items():
                        standardized_list.append({"code": code, "description": desc})
                
                # Caso B: El JSON ya es una lista [{"code": "...", "description": "..."}, ...]
                elif isinstance(data, list):
                    print("   ➜ Detectado formato Lista. Procesando...")
                    # Algunos JSON usan llaves distintas, normalizamos aquí si es necesario
                    standardized_list = data

                # Guardar el archivo limpio y listo para importar
                with open(FILENAME, 'w', encoding='utf-8') as f:
                    json.dump(standardized_list, f, indent=4)
                
                count = len(standardized_list)
                print(f"\n✅ ¡ÉXITO! Se descargó una base de datos con {count} códigos.")
                print(f"📁 Archivo guardado como: {FILENAME}")
                return # Terminamos si tuvimos éxito
            else:
                print("   ❌ Error en la descarga. Probando siguiente fuente...")
        except Exception as e:
            print(f"   ❌ Fallo técnico: {e}. Probando siguiente fuente...")

    print("\n⚠️ Todas las fuentes fallaron. Verifica tu conexión a internet.")

if __name__ == "__main__":
    download_dataset()