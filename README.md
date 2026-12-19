# palindromo-antissimetrico

Verificador de palíndromos em Python usando **matriz antissimétrica** (produto exterior / *wedge product*) com NumPy.

> **Nota:** Projeto didático de Álgebra Linear (complexidade de tempo e memória $O(N^2)$ devido à construção da matriz $N \times N$).

## A matemática por trás

1. Normalizamos a frase removendo acentos, espaços e pontuação.
2. Convertemos os caracteres em códigos numéricos formando o vetor $\mathbf{v} \in \mathbb{R}^n$ e seu inverso $\mathbf{w} \in \mathbb{R}^n$.
3. Construímos a matriz antissimétrica:

$$A = \mathbf{v}\mathbf{w}^T - \mathbf{w}\mathbf{v}^T$$

- $A$ é **sempre antissimétrica**, pois $A^T = \mathbf{w}\mathbf{v}^T - \mathbf{v}\mathbf{w}^T = -A$.
- $A = \mathbf{0}$ acontece se, e somente se, $\mathbf{w} = c\mathbf{v}$ para algum escalar $c$.
- Como todos os códigos ASCII/Unicode são **positivos** ($v_i > 0$) e $\|\mathbf{w}\| = \|\mathbf{v}\|$, a única possibilidade é $c = +1$, ou seja, $\mathbf{w} = \mathbf{v}$.
- Geometricamente, $\|A\|_F = 0$ significa que $\mathbf{v}$ e sua reflexão $\mathbf{w}$ são colineares (área orientada nula) — logo, a entrada é um **palíndromo**.

## Como executar

```bash
pip install numpy
python palindromo_antissimetrico.py
```
