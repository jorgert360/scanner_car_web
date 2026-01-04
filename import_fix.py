#!/usr/bin/env python3
"""
import_fix.py - Script ETL para recuperar códigos OBD de un JSON con estructura corrupta.

El JSON tiene claves fijas, pero los valores reales están:
- Código: en la clave "P0100"
- Descripción: en la clave "Mass or Volume Air Flow Circuit Malfunction"
"""

import json
import sqlite3


def determine_make(code: str) -> str:
    """Determina si el código es Universal o Specific basado en su prefijo."""
    universal_prefixes = ('P0', 'B0', 'C0', 'U0')
    if code.upper().startswith(universal_prefixes):
        return "Universal"
    return "Specific"


def main():
    json_file = "codes_dump.json"
    db_file = "obd_codes.db"
    
    # Contador de códigos procesados
    codes_imported = 0
    errors_count = 0
    
    # Conectar a la base de datos SQLite
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    
    # Crear tabla si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS obd_codes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            make TEXT NOT NULL,
            is_translated INTEGER DEFAULT 0,
            symptoms TEXT,
            solutions TEXT
        )
    ''')
    conn.commit()
    
    # Cargar JSON
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo {json_file}")
        return
    except json.JSONDecodeError as e:
        print(f"❌ Error al parsear JSON: {e}")
        return
    
    # Procesar cada entrada
    for row in data:
        try:
            # EL TRUCO: Las claves corruptas contienen los valores reales
            # La clave "P0100" contiene el código real
            # La clave "Mass or Volume..." contiene la descripción real
            
            code = row.get("P0100", "").strip()
            title = row.get("Mass or Volume Air Flow Circuit Malfunction", "").strip()
            
            # Validar que tengamos datos
            if not code or not title:
                errors_count += 1
                continue
            
            # Determinar make basado en prefijo
            make = determine_make(code)
            
            # Insertar en la base de datos (INSERT OR IGNORE para evitar duplicados)
            cursor.execute('''
                INSERT OR IGNORE INTO obd_codes 
                (code, title, description, make, is_translated, symptoms, solutions)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                code,
                title,
                title,  # description igual que title por ahora
                make,
                0,  # is_translated = False
                "Pendiente de IA",
                "Pendiente de IA"
            ))
            
            if cursor.rowcount > 0:
                codes_imported += 1
                
        except Exception as e:
            errors_count += 1
            # Continuar con la siguiente fila sin detenerse
            continue
    
    # Guardar cambios
    conn.commit()
    conn.close()
    
    print(f"[OK] Se recuperaron e importaron {codes_imported} codigos correctamente")
    if errors_count > 0:
        print(f"[ADVERTENCIA] {errors_count} filas con errores fueron ignoradas")


if __name__ == "__main__":
    main()
