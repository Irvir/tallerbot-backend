import json
import sys
import os

# Agregar raíz al path para importar app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.gemini_service import procesar_audio_cotizacion

if __name__ == "__main__":
    ruta = "tests/ejemplo_mecanico.ogg"
    if not os.path.exists(ruta):
        print(f"Coloca un audio .ogg en {ruta} antes de ejecutar.")
        sys.exit(1)

    print("Procesando audio con Gemini 2.5 Flash...")
    resultado = procesar_audio_cotizacion(ruta)
    print(json.dumps(resultado, indent=2, ensure_ascii=False))
