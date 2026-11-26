"""Deducao natural com as seis regras da lista."""

from dataclasses import dataclass

from formula import Bin, Nao, texto


@dataclass(frozen=True)
class Passo:
    formula: object
    regra: str
    usadas: tuple


def _binarias(a, b):
    if isinstance(a, Bin) and a.op == "->":
        if b == a.esq:
            yield a.dir, "MP"
        if isinstance(b, Nao) and b.filho == a.dir:
            yield Nao(a.esq), "MT"
        if isinstance(b, Bin) and b.op == "->" and b.esq == a.dir:
            yield Bin("->", a.esq, b.dir), "SH"
    if isinstance(a, Bin) and a.op == "|":
        if isinstance(b, Nao) and b.filho == a.esq:
            yield a.dir, "SD"
        if isinstance(b, Nao) and b.filho == a.dir:
            yield a.esq, "SD"


def tamanho(f):
    if isinstance(f, Bin):
        return 1 + tamanho(f.esq) + tamanho(f.dir)
    if isinstance(f, Nao):
        return 1 + tamanho(f.filho)
    return 1


def deduzir(premissas, conclusao):
    passos = []
    posicao = {}
    for f in premissas:
        passos.append(Passo(f, "premissa", ()))
        posicao.setdefault(f, len(passos))

    limite = max([tamanho(f) for f in premissas] + [tamanho(conclusao)])

    while conclusao not in posicao:
        novos = []
        atuais = list(passos)
        for i, a in enumerate(atuais, 1):
            if isinstance(a.formula, Bin) and a.formula.op == "&":
                for lado in (a.formula.esq, a.formula.dir):
                    novos.append((lado, "E&", (i,)))
            for j, b in enumerate(atuais, 1):
                for f, regra in _binarias(a.formula, b.formula):
                    novos.append((f, regra, (i, j)))
                if i < j:
                    novo = Bin("&", a.formula, b.formula)
                    if tamanho(novo) <= limite:
                        novos.append((novo, "I&", (i, j)))

        acrescentou = False
        for f, regra, usadas in novos:
            if f not in posicao:
                passos.append(Passo(f, regra, usadas))
                posicao[f] = len(passos)
                acrescentou = True
        if not acrescentou or len(passos) > 300:
            return None

    usados = set()

    def visita(i):
        if i in usados:
            return
        for u in passos[i - 1].usadas:
            visita(u)
        usados.add(i)

    visita(posicao[conclusao])
    ordenados = sorted(usados)
    mapa = {antigo: novo for novo, antigo in enumerate(ordenados, 1)}
    return [
        Passo(passos[a - 1].formula, passos[a - 1].regra,
              tuple(mapa[u] for u in passos[a - 1].usadas))
        for a in ordenados
    ]


def mostrar(prova):
    if prova is None:
        print("nao foi possivel provar com as seis regras")
        return
    for i, p in enumerate(prova, 1):
        if p.usadas:
            just = "%s %s" % (p.regra, ",".join(str(u) for u in p.usadas))
        else:
            just = p.regra
        print("%d. %-18s %s" % (i, texto(p.formula), just))


if __name__ == "__main__":
    from formula import ler

    casos = [
        (["p -> q", "q -> r", "~r"], "~p"),
        (["p | q", "~p"], "q"),
        (["p", "q"], "p & q"),
        (["p & q"], "q"),
        (["p -> q", "q"], "p"),
    ]
    for premissas, conclusao in casos:
        print("premissas:", ", ".join(premissas), "| conclusao:", conclusao)
        mostrar(deduzir([ler(s) for s in premissas], ler(conclusao)))
        print()
