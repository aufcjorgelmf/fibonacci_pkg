def fibonacci_iterativo(n: int) -> list:
    """Retorna a sequência de Fibonacci até o n-ésimo termo usando abordagem iterativa."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    sequencia = [0, 1]
    for _ in range(2, n):
        sequencia.append(sequencia[-1] + sequencia[-2])
    return sequencia


def fibonacci_recursivo(n: int) -> int:
    """Retorna o n-ésimo termo da sequência de Fibonacci usando recursão."""
    if n <= 0:
        raise ValueError("O índice deve ser positivo")
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    return fibonacci_recursivo(n - 1) + fibonacci_recursivo(n - 2)
