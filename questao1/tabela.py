"""Tabela-verdade e comparacao de equivalencia."""

from itertools import product

from formula import avaliar, ler, texto, variaveis


def V(b):
    return "V" if b else "F"


def combinacoes(vs):
    for valores in product([False, True], repeat=len(vs)):
        yield dict(zip(vs, valores))


def imprimir_tabela(f):
    vs = sorted(variaveis(f))
    print("  ".join(vs) + "  |  " + texto(f))
    print("-" * (8 * len(vs) + len(texto(f))))
    for val in combinacoes(vs):
        colunas = "  ".join(V(val[v]) for v in vs)
        print(colunas + "  |  " + V(avaliar(f, val)))


def equivalentes(a, b):
    """Devolve (True, None) ou (False, valoracao do contraexemplo)."""
    vs = sorted(variaveis(a) | variaveis(b))
    for val in combinacoes(vs):
        if avaliar(a, val) != avaliar(b, val):
            return False, val
    return True, None


if __name__ == "__main__":
    a, b = ler("p -> q"), ler("~p | q")
    print("A:")
    imprimir_tabela(a)
    print()
    print("B:")
    imprimir_tabela(b)
    print()
    print("equivalentes?", equivalentes(a, b)[0])

    print()
    c, d = ler("p & q"), ler("p | q")
    ok, contra = equivalentes(c, d)
    print("p & q e p | q equivalentes?", ok)
    if contra:
        print("contraexemplo:", {k: V(v) for k, v in contra.items()})
