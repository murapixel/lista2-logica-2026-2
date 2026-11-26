"""Teste de satisfatibilidade de uma FNC.

Busca com retorno e propagacao de clausula unitaria.
"""

from normal import fnc
from formula import ler


def sat(clausulas, valoracao=None):
    """Devolve uma valoracao que satisfaz, ou None se nao existir."""
    valoracao = dict(valoracao or {})

    pendentes = []
    for c in clausulas:
        if any(n in valoracao and valoracao[n] == pos for n, pos in c):
            continue
        nova = [(n, pos) for n, pos in c if n not in valoracao]
        if not nova:
            return None
        pendentes.append(nova)

    if not pendentes:
        return valoracao

    for c in pendentes:
        if len(c) == 1:
            nome, pos = c[0]
            nova = dict(valoracao)
            nova[nome] = pos
            return sat(pendentes, nova)

    nome = pendentes[0][0][0]
    for escolha in (True, False):
        nova = dict(valoracao)
        nova[nome] = escolha
        resultado = sat(pendentes, nova)
        if resultado is not None:
            return resultado
    return None


def completa(clausulas, valoracao):
    vs = sorted({n for c in clausulas for n, _ in c})
    return {v: valoracao.get(v, False) for v in vs}


if __name__ == "__main__":
    casos = [
        "(p | q) & (~p | q) & (p | ~q)",
        "(p | q) & (~p | q) & (p | ~q) & (~p | ~q)",
        "p & ~p",
        "p | ~p",
        "(p | r) & (q | r) & ~r",
    ]
    for s in casos:
        cs = fnc(ler(s))
        r = sat(cs)
        if r is None:
            print(s, "-> insatisfativel")
        else:
            valores = completa(cs, r)
            print(s, "->", ", ".join("%s=%s" % (k, "V" if v else "F") for k, v in valores.items()) or "sem variaveis")
