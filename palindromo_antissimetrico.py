"""Verificador de palíndromos usando matriz antissimétrica (A = v w^T - w v^T)."""

from __future__ import annotations

import unicodedata
import numpy as np


def normalizar_frase(frase: str) -> str:
    """Remove acentos, espaços e pontuação, mantendo apenas caracteres alfanuméricos em maiúsculo."""
    sem_acentos = "".join(
        ch for ch in unicodedata.normalize("NFKD", frase) if not unicodedata.combining(ch)
    )
    return "".join(ch for ch in sem_acentos if ch.isalnum()).upper()


def palavra_para_vetor(palavra: str) -> np.ndarray:
    """Converte a string em um vetor coluna de códigos numéricos (ASCII/Unicode)."""
    return np.array([ord(ch) for ch in palavra], dtype=np.int64)


def matriz_antissimetrica(vetor_v: np.ndarray) -> np.ndarray:
    """Constrói A = v w^T - w v^T, onde w é o vetor invertido de v.

    Propriedades:
    - A^T = -A (sempre antissimétrica).
    - Como v_i > 0 e ||v|| = ||w||, A == 0 se, e somente se, w == v (palíndromo).
    """
    vetor_w = vetor_v[::-1]
    return np.outer(vetor_v, vetor_w) - np.outer(vetor_w, vetor_v)


def eh_palindromo(frase: str, verbose: bool = False) -> bool:
    """Retorna True se a frase for um palíndromo via matriz antissimétrica nula."""
    normalizada = normalizar_frase(frase)
    n = len(normalizada)

    if n == 0:
        if verbose:
            print("Entrada vazia ou sem caracteres alfanuméricos válidos.")
        return False

    vetor_v = palavra_para_vetor(normalizada)
    matriz_a = matriz_antissimetrica(vetor_v)
    eh_nula = not np.any(matriz_a)

    if verbose:
        norma_f = float(np.linalg.norm(matriz_a, ord="fro"))
        print(f"Testando '{normalizada}' em R^{n} (matriz antissimétrica {n}x{n})")
        print(f"Antissimetria (A^T == -A): {np.array_equal(matriz_a.T, -matriz_a)}")
        print(f"Norma de Frobenius ||A||_F = {norma_f:.2f}")

    return bool(eh_nula)


if __name__ == "__main__":
    entrada = input("Digite uma palavra ou frase: ")
    if eh_palindromo(entrada, verbose=True):
        print(f"A entrada '{entrada}' é um palíndromo! (A = 0, área orientada nula)")
    else:
        print(f"A entrada '{entrada}' não é um palíndromo. (A ≠ 0, v e w não são colineares)")
