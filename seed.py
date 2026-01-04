"""
Seed Script - Populate the database with OBD2 codes (SEO Optimized)
Run this script to initialize the database with sample data.
"""
from app import app, db
from models import OBDCode

# OBD2 codes with SEO-optimized structure
OBD_CODES_DATA = [
    # Powertrain Codes (P)
    {
        'code': 'P0100',
        'title': 'Falla del Sensor MAF (Flujo de Masa de Aire)',
        'description': 'El sensor MAF mide la cantidad de aire que entra al motor. Cuando falla, la computadora no puede calcular correctamente la mezcla aire-combustible.',
        'symptoms': 'Ralentí inestable, pérdida de potencia, consumo excesivo de combustible, dificultad para arrancar, aceleración irregular.',
        'causes': 'Sensor MAF defectuoso, conexiones eléctricas sueltas o corroídas, fugas en el sistema de admisión, filtro de aire muy sucio.',
        'solutions': '1. Limpiar el sensor MAF con limpiador específico. 2. Verificar conexiones eléctricas. 3. Revisar fugas de aire en la admisión. 4. Cambiar filtro de aire. 5. Reemplazar sensor si persiste.',
        'severity': 'Moderada'
    },
    {
        'code': 'P0101',
        'title': 'Rango/Rendimiento Incorrecto del Sensor MAF',
        'description': 'El sensor MAF envía señales fuera del rango esperado por la computadora del vehículo, indicando lecturas incorrectas del flujo de aire.',
        'symptoms': 'Aceleración deficiente, humo negro del escape, consumo elevado de gasolina, motor ahogado.',
        'causes': 'Sensor MAF contaminado o defectuoso, fugas de vacío, filtro de aire obstruido, tubo de admisión roto.',
        'solutions': '1. Limpiar el sensor MAF con limpiador electrónico. 2. Inspeccionar tubo de admisión. 3. Revisar el sistema de vacío. 4. Reemplazar sensor si es necesario.',
        'severity': 'Moderada'
    },
    {
        'code': 'P0300',
        'title': 'Fallo de Encendido Aleatorio en Múltiples Cilindros',
        'description': 'Se detectan fallos de encendido en varios cilindros sin un patrón definido. Esto significa que la combustión no ocurre correctamente.',
        'symptoms': 'Motor tembloroso, pérdida notable de potencia, luz Check Engine parpadeando, vibraciones al acelerar, explosiones en el escape.',
        'causes': 'Bujías desgastadas, cables de bujía defectuosos, bobinas de encendido fallando, inyectores sucios u obstruidos, baja compresión.',
        'solutions': '1. Revisar y reemplazar bujías. 2. Verificar cables de alta tensión. 3. Probar bobinas de encendido. 4. Limpiar o reemplazar inyectores. 5. Realizar prueba de compresión.',
        'severity': 'Crítica/No conducir'
    },
    {
        'code': 'P0301',
        'title': 'Fallo de Encendido Detectado en Cilindro 1',
        'description': 'El cilindro número 1 del motor no está realizando la combustión correctamente, causando pérdida de potencia y daño potencial al catalizador.',
        'symptoms': 'Vibración del motor, pérdida de potencia, consumo irregular de combustible, luz Check Engine encendida o parpadeando.',
        'causes': 'Bujía del cilindro 1 defectuosa, bobina de encendido dañada, inyector obstruido, baja compresión en ese cilindro.',
        'solutions': '1. Reemplazar bujía del cilindro 1. 2. Probar bobina de encendido con multímetro. 3. Verificar inyector. 4. Medir compresión del cilindro.',
        'severity': 'Crítica/No conducir'
    },
    {
        'code': 'P0420',
        'title': 'Eficiencia Baja del Convertidor Catalítico (Banco 1)',
        'description': 'El convertidor catalítico no está limpiando los gases de escape eficientemente. Esto puede indicar daño interno del catalizador.',
        'symptoms': 'Luz Check Engine encendida, posible olor a azufre o huevos podridos, fallo en prueba de emisiones, pérdida leve de potencia.',
        'causes': 'Convertidor catalítico deteriorado o dañado, sensor de oxígeno defectuoso (upstream o downstream), fugas en el sistema de escape.',
        'solutions': '1. Verificar sensores de oxígeno con escáner. 2. Inspeccionar fugas en el escape. 3. Probar eficiencia del catalizador. 4. Reemplazar convertidor catalítico si es necesario.',
        'severity': 'Moderada'
    },
    {
        'code': 'P0171',
        'title': 'Mezcla de Combustible Demasiado Pobre (Banco 1)',
        'description': 'La computadora detecta que hay demasiado aire y poco combustible en la mezcla. El motor está funcionando "pobre".',
        'symptoms': 'Ralentí irregular, dificultad para acelerar, posibles explosiones en el escape (backfire), pérdida de potencia en subidas.',
        'causes': 'Fuga de vacío en la admisión, sensor MAF sucio, bomba de combustible débil, inyectores obstruidos, filtro de combustible tapado.',
        'solutions': '1. Buscar fugas de vacío con humo o spray. 2. Limpiar o reemplazar sensor MAF. 3. Verificar presión de combustible. 4. Limpiar inyectores.',
        'severity': 'Moderada'
    },
    {
        'code': 'P0172',
        'title': 'Mezcla de Combustible Demasiado Rica (Banco 1)',
        'description': 'La computadora detecta exceso de combustible en relación al aire. El motor está funcionando "rico".',
        'symptoms': 'Humo negro del escape, olor fuerte a gasolina, consumo excesivo, bujías negras con hollín, posible fallo del catalizador.',
        'causes': 'Inyectores con fugas internas, regulador de presión defectuoso, sensor de oxígeno malo, filtro de aire muy sucio.',
        'solutions': '1. Verificar inyectores (prueba de goteo). 2. Revisar regulador de presión de combustible. 3. Reemplazar sensor O2 si es necesario. 4. Cambiar filtro de aire.',
        'severity': 'Moderada'
    },
    {
        'code': 'P0401',
        'title': 'Flujo Insuficiente en Sistema EGR',
        'description': 'El sistema de Recirculación de Gases de Escape (EGR) no está fluyendo correctamente, afectando el control de emisiones.',
        'symptoms': 'Golpeteo del motor (detonación), aumento de emisiones contaminantes, rendimiento reducido, posible sobrecalentamiento.',
        'causes': 'Válvula EGR obstruida con carbón, conductos de EGR tapados, sensor de posición EGR defectuoso, solenoide EGR dañado.',
        'solutions': '1. Limpiar válvula EGR con limpiador de carburador. 2. Limpiar conductos de recirculación. 3. Verificar funcionamiento del solenoide. 4. Reemplazar válvula si es necesario.',
        'severity': 'Baja'
    },
    {
        'code': 'P0442',
        'title': 'Fuga Pequeña en Sistema EVAP',
        'description': 'Se detectó una fuga menor en el sistema de control de emisiones evaporativas, que previene que los vapores de gasolina escapen.',
        'symptoms': 'Luz Check Engine encendida, posible olor leve a gasolina cerca del tanque, sin síntomas de manejo perceptibles.',
        'causes': 'Tapa del tanque floja, dañada o sin sellar bien, mangueras EVAP agrietadas, válvula de purga con fuga pequeña.',
        'solutions': '1. Apretar o reemplazar la tapa de combustible. 2. Inspeccionar mangueras del sistema EVAP. 3. Realizar prueba de humo para encontrar la fuga.',
        'severity': 'Baja'
    },
    {
        'code': 'P0455',
        'title': 'Fuga Grande en Sistema EVAP',
        'description': 'Existe una fuga significativa en el sistema EVAP, permitiendo que vapores de combustible escapen a la atmósfera.',
        'symptoms': 'Luz Check Engine encendida, olor notable a gasolina, posible dificultad para llenar el tanque.',
        'causes': 'Tapa de combustible faltante o muy dañada, manguera EVAP desconectada, tanque de carbón activado roto o dañado.',
        'solutions': '1. Verificar que la tapa esté puesta correctamente. 2. Inspeccionar visualmente todas las mangueras EVAP. 3. Revisar canister de carbón activado.',
        'severity': 'Baja'
    },
    {
        'code': 'P0500',
        'title': 'Falla del Sensor de Velocidad del Vehículo (VSS)',
        'description': 'El sensor que mide la velocidad del vehículo no está enviando señal correcta a la computadora.',
        'symptoms': 'Velocímetro no funciona o marca incorrectamente, cambios erráticos de la transmisión automática, luz ABS encendida.',
        'causes': 'Sensor VSS defectuoso, cableado dañado o cortado, conector corroído, problemas en el piñón del sensor.',
        'solutions': '1. Reemplazar sensor de velocidad. 2. Verificar cableado y conectores. 3. Limpiar conexiones. 4. Revisar el piñón del sensor.',
        'severity': 'Moderada'
    },
    {
        'code': 'P0700',
        'title': 'Falla General del Sistema de Transmisión',
        'description': 'La computadora del motor detectó que hay un problema en el módulo de control de la transmisión (TCM).',
        'symptoms': 'Luz de transmisión encendida, cambios bruscos o tardíos, transmisión en modo de emergencia (limp mode), no pasa de segunda.',
        'causes': 'Problema interno en la transmisión, módulo TCM defectuoso, bajo nivel de fluido, solenoide de cambio dañado.',
        'solutions': '1. Verificar nivel y estado del fluido de transmisión. 2. Escanear módulo TCM para códigos específicos. 3. Revisar solenoides. 4. Llevar con especialista en transmisiones.',
        'severity': 'Crítica/No conducir'
    },
    
    # Body Codes (B)
    {
        'code': 'B0001',
        'title': 'Falla en Circuito del Airbag del Conductor',
        'description': 'Existe un problema en el circuito eléctrico del airbag frontal del conductor, lo que puede impedir su despliegue en un accidente.',
        'symptoms': 'Luz de airbag (SRS) encendida permanentemente, el airbag podría no desplegarse en una colisión.',
        'causes': 'Módulo de airbag defectuoso, cableado del volante dañado, clockspring (reloj espiral) roto, conector suelto.',
        'solutions': '1. NO intentar reparación casera (sistema de seguridad). 2. Llevar a taller especializado en sistemas SRS. 3. Escanear con equipo profesional. 4. Reemplazar componente dañado.',
        'severity': 'Crítica/No conducir'
    },
    {
        'code': 'B0100',
        'title': 'Falla del Sensor de Impacto Frontal Izquierdo',
        'description': 'El sensor que detecta colisiones frontales del lado izquierdo no está funcionando correctamente.',
        'symptoms': 'Luz de airbag encendida permanentemente, sistema SRS desactivado.',
        'causes': 'Sensor de impacto dañado físicamente, cableado cortado, módulo de airbag defectuoso, daño previo por colisión no reparado.',
        'solutions': '1. Inspeccionar sensor de impacto visualmente. 2. Verificar cableado hasta el módulo. 3. Llevar a técnico certificado en sistemas SRS.',
        'severity': 'Crítica/No conducir'
    },
    
    # Chassis Codes (C)
    {
        'code': 'C0035',
        'title': 'Falla del Sensor de Velocidad de Rueda Trasera Izquierda',
        'description': 'El sensor ABS de la rueda trasera izquierda no envía señal correcta al módulo de frenos antibloqueo.',
        'symptoms': 'Luz de ABS encendida, frenos ABS no funcionan, posible luz de tracción encendida, frenos convencionales siguen funcionando.',
        'causes': 'Sensor ABS defectuoso, rotor del sensor (reluctor) dañado o sucio, cableado cortado o corroído, gap incorrecto.',
        'solutions': '1. Limpiar el sensor y el rotor con limpiador de frenos. 2. Verificar la distancia (gap) del sensor. 3. Revisar cableado. 4. Reemplazar sensor si es necesario.',
        'severity': 'Moderada'
    },
    {
        'code': 'C0050',
        'title': 'Falla del Sensor de Velocidad de Rueda Delantera Derecha',
        'description': 'El sensor ABS de la rueda delantera derecha está reportando lecturas incorrectas o no envía señal.',
        'symptoms': 'Luz de ABS encendida, luz de control de tracción encendida, sistema ABS desactivado.',
        'causes': 'Sensor ABS frontal derecho dañado, contaminación del sensor con suciedad o limadura metálica, gap incorrecto, cableado dañado.',
        'solutions': '1. Limpiar área del sensor y rotor. 2. Verificar gap entre sensor y rotor. 3. Inspeccionar cableado. 4. Reemplazar sensor si está dañado.',
        'severity': 'Moderada'
    },
    
    # Network Codes (U)
    {
        'code': 'U0100',
        'title': 'Pérdida de Comunicación con ECM/PCM Principal',
        'description': 'Los módulos del vehículo no pueden comunicarse con la computadora principal del motor. El bus CAN tiene un problema.',
        'symptoms': 'Múltiples luces de advertencia encendidas, vehículo no arranca, varios sistemas no responden, motor se apaga inesperadamente.',
        'causes': 'ECU principal defectuosa, problemas en el bus de comunicación CAN, fusible quemado, cableado de red dañado.',
        'solutions': '1. Verificar fusibles relacionados con la ECU. 2. Revisar alimentación de la computadora. 3. Inspeccionar cableado del bus CAN. 4. Llevar a taller con equipo de diagnóstico avanzado.',
        'severity': 'Crítica/No conducir'
    },
    {
        'code': 'U0101',
        'title': 'Pérdida de Comunicación con Módulo de Transmisión (TCM)',
        'description': 'La computadora del motor no puede comunicarse con el módulo de control de la transmisión automática.',
        'symptoms': 'Transmisión en modo de emergencia, cambios erráticos o no cambia, luz de transmisión encendida.',
        'causes': 'Módulo TCM defectuoso, problemas de comunicación en bus CAN, cableado dañado entre módulos, fusible quemado.',
        'solutions': '1. Verificar fusibles del TCM. 2. Inspeccionar conectores del módulo de transmisión. 3. Diagnosticar bus de comunicación CAN. 4. Probar módulo TCM.',
        'severity': 'Crítica/No conducir'
    },
    {
        'code': 'U0121',
        'title': 'Pérdida de Comunicación con Módulo ABS',
        'description': 'La red del vehículo perdió comunicación con el módulo de control del sistema de frenos antibloqueo.',
        'symptoms': 'Luz de ABS encendida, posible pérdida de función ABS, luz de estabilidad encendida.',
        'causes': 'Módulo ABS defectuoso, problema en la red de comunicación CAN, fusible quemado, cableado dañado.',
        'solutions': '1. Verificar fusibles del sistema ABS. 2. Revisar alimentación del módulo. 3. Inspeccionar comunicación de red. 4. Probar módulo ABS con escáner.',
        'severity': 'Moderada'
    },
]


def seed_database():
    """Seed the database with OBD2 codes."""
    with app.app_context():
        # Drop and recreate tables to apply new schema
        db.drop_all()
        db.create_all()
        print("🔄 Base de datos recreada con nuevo esquema SEO.")
        
        # Insert new codes
        codes_added = 0
        for code_data in OBD_CODES_DATA:
            code = OBDCode(**code_data)
            db.session.add(code)
            codes_added += 1
        
        db.session.commit()
        print(f"✅ Base de datos poblada con {codes_added} códigos OBD2.")
        print("\n📊 Resumen por categoría:")
        
        # Count by category prefix
        categories = {'P': 0, 'B': 0, 'C': 0, 'U': 0}
        for code_data in OBD_CODES_DATA:
            prefix = code_data['code'][0]
            categories[prefix] = categories.get(prefix, 0) + 1
        
        category_names = {
            'P': 'Powertrain (Motor)',
            'B': 'Body (Carrocería)', 
            'C': 'Chassis (Chasis)',
            'U': 'Network (Red)'
        }
        for prefix, count in categories.items():
            if count > 0:
                print(f"   • {category_names[prefix]}: {count} códigos")


if __name__ == '__main__':
    seed_database()
