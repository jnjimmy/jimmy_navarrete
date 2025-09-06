# Calculadora Simple - Proyecto de Asignatura Anterior
# Autor: jimmy Navarrete
# Fecha: 06/09/2024

def sumar(a, b):
    """Función para sumar dos números"""
    return a + b

def restar(a, b):
    """Función para restar dos números"""
    return a - b

def multiplicar(a, b):
    """Función para multiplicar dos números"""
    return a * b

def dividir(a, b):
    """Función para dividir dos números"""
    if b != 0:
        return a / b
    else:
        return "Error: División por cero"

def calculadora():
    """Función principal de la calculadora"""
    print("=== CALCULADORA SIMPLE ===")
    print("1. Sumar")
    print("2. Restar") 
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    
    while True:
        opcion = input("\nSeleccione una opción (1-5): ")
        
        if opcion == '5':
            print("¡Gracias por usar la calculadora!")
            break
        
        if opcion in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))
                
                if opcion == '1':
                    resultado = sumar(num1, num2)
                    operacion = "suma"
                elif opcion == '2':
                    resultado = restar(num1, num2)
                    operacion = "resta"
                elif opcion == '3':
                    resultado = multiplicar(num1, num2)
                    operacion = "multiplicación"
                elif opcion == '4':
                    resultado = dividir(num1, num2)
                    operacion = "división"
                
                print(f"\nResultado de la {operacion}: {resultado}")
                
            except ValueError:
                print("Error: Ingrese números válidos")
        else:
            print("Opción no válida. Intente nuevamente.")

# Ejecutar calculadora si se ejecuta directamente
if __name__ == "__main__":
    calculadora()