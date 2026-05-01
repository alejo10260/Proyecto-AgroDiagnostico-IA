from creador_arbol import creador_arbol
from ArbolDecision import ArbolDecision
from OllamaService import OllamaService
from MotorDiagnostico import MotorDiagnostico


def main():
    print("🌱 SISTEMA DE DIAGNÓSTICO DE PLANTAS 🌱\n")

    # 1. Crear el árbol
    creador = creador_arbol()
    raiz = creador.crear_arbol()
    arbol = ArbolDecision(raiz)

    # 2. Inicializar IA (Ollama)
    ia = OllamaService()

    # 3. Motor de diagnóstico
    motor = MotorDiagnostico(arbol, ia)

    print("🔍 Iniciando diagnóstico...\n")

    # 4. Ejecutar diagnóstico (solo devuelve IA)
    respuesta_ia = motor.ejecutar()

    # 5. Mostrar solo resultado final
    print("\n🤖 Diagnóstico final:")
    print(respuesta_ia)


# Ejecutar el programa
if __name__ == "__main__":
    main()
    