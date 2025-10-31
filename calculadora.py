
def sumar(a, b):
	return a + b
def restar(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: División por cero no permitida"

def main():
    while True:
        print("\n" + "="*40)
        print("Calculadora básica")
        print("="*40)
        print("Seleccione su operación:")
        print("1. Sumar")
        print("2. Restar") 
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")
        print("="*40)
        
        try:
            operacion = int(input("Ingrese su opción (1-5): "))
            
            if operacion == 5:
                print("¡Gracias por usar la calculadora!")
                break
            
            if operacion not in [1, 2, 3, 4]:
                print("Operación no válida. Por favor seleccione una opción del 1 al 5.")
                continue
                
            print("Digite el primer número:")
            num1 = float(input())
            print("Digite el segundo número:")
            num2 = float(input())
            
            if operacion == 1:
                resultado = sumar(num1, num2)
                print(f"La suma es: {resultado}")
            elif operacion == 2:
                resultado = restar(num1, num2)
                print(f"La resta es: {resultado}")
            elif operacion == 3:
                resultado = multiplicar(num1, num2)
                print(f"La multiplicación es: {resultado}")
            elif operacion == 4:
                resultado = dividir(num1, num2)
                print(f"La división es: {resultado}")
                
        except ValueError:
            print("Error: Por favor ingrese un número válido.")
        except Exception as e:
            print(f"Error inesperado: {e}")
            
        input("\nPresione Enter para continuar...")   
if __name__ == "__main__":
    main()  