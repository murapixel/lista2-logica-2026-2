"""Verificacao algebrica de equivalencia.

Reescreve as duas sentencas com as leis ate a lista de casos em que cada uma
e verdadeira. Listas iguais significam equivalencia.
"""

from formula import ler, texto, variaveis
from normal import blocos, empurra_nao, sem_bic, sem_imp, simplifica


def etapas(f):
    atual = f
    lista = []
    for regra, funcao in [
        ("bicondicional", sem_bic),
        ("implicacao", sem_imp),
        ("De Morgan e dupla negacao", empurra_nao),
    ]:
        novo = funcao(atual)
        if texto(novo) != texto(atual):
            lista.append((regra, novo))
        atual = novo
    return lista, simplifica(blocos(atual, "|", "&"))


def mintermos(termos, vs):
    saida = set()
    for t in termos:
        parciais = [frozenset(t)]
        for v in vs:
            if any(n == v for n, _ in t):
                continue
            novos = []
            for p in parciais:
                novos.append(p | {(v, True)})
                novos.append(p | {(v, False)})
            parciais = novos
        saida.update(parciais)
    return saida


def texto_mintermo(m):
    return " & ".join(nome if pos else "~" + nome for nome, pos in sorted(m))


def mostra(nome, f, passos, casos):
    print(nome + ": " + texto(f))
    for regra, g in passos:
        print("   " + regra + ": " + texto(g))
    if casos:
        print("   casos: " + " | ".join("(" + texto_mintermo(m) + ")" for m in casos))
    else:
        print("   casos: nenhum")


def verifica(a, b):
    vs = sorted(variaveis(a) | variaveis(b))
    passos_a, termos_a = etapas(a)
    passos_b, termos_b = etapas(b)
    ca = mintermos(termos_a, vs)
    cb = mintermos(termos_b, vs)
    return (passos_a, ca), (passos_b, cb), ca == cb


if __name__ == "__main__":
    pares = [
        ("p -> q", "~p | q"),
        ("p <-> q", "(p & q) | (~p & ~q)"),
        ("p & q", "p | q"),
        ("p | (p & q)", "p"),
    ]
    for sa, sb in pares:
        a, b = ler(sa), ler(sb)
        (pa, ca), (pb, cb), ok = verifica(a, b)
        print("=" * 40)
        mostra("A", a, pa, ca)
        mostra("B", b, pb, cb)
        print("   equivalentes" if ok else "   nao equivalentes")
        print()
