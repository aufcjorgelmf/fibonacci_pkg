from fibonacci_pkg import fibonacci_iterativo, fibonacci_recursivo

def main():
    print("=== Série de Fibonacci ===")
    n = int(input("Digite quantos termos deseja: "))

    # Usando a versão iterativa
    print(f"Sequência (iterativa) até {n} termos:")
    print(fibonacci_iterativo(n))

    # Usando a versão recursiva
    if n > 0:
        print(f"\nO {n}-ésimo termo (recursivo) é:")
        print(fibonacci_recursivo(n))

if __name__ == "__main__":
    main()
