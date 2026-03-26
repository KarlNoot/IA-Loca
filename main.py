# main.py
from entidades.paranoia import Paranoia
from entidades.paranoiaerror import ParanoiaError

def main():
    print("=== Sistema de Validación Paranoia ===")
    
    while True:
        print("\n--- Menú Principal ---")
        print("1. Ejecutar IA (validar prompt)")
        print("2. Cerrar programa")
        
        opcion = input("Selecciona una opción (1-2): ")
        
        if opcion == "1":
            prompt = input("\nIngresa el texto a validar: ")
            validador = Paranoia(prompt)
            try:
                resultado = validador.responder()
                print(resultado)
            except ParanoiaError:
                # La excepción ya se mostró dentro de responder()
                print("Por favor, intenta con otro texto.")
            except Exception as e:
                print(f"Error inesperado: {e}")
                
        elif opcion == "2":
            print("Cerrando programa...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()