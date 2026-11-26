"""Casos fixos para conferir o sistema."""

from algebra import verifica
from formula import ler
from normal import confere, fnc, fnd
from sat import sat
from tabela import equivalentes


def marca(nome, condicao):
    print(("ok    " if condicao else "FALHA ") + nome)
    return bool(condicao)


def main():
    r = []

    r.append(marca("equivalencia: p -> q e ~p | q",
                   equivalentes(ler("p -> q"), ler("~p | q"))[0]))
    r.append(marca("nao equivalencia: p & q e p | q",
                   not equivalentes(ler("p & q"), ler("p | q"))[0]))

    f = ler("~(p & q) -> r")
    r.append(marca("FNC equivalente a ~(p & q) -> r", confere(f, fnc(f), True)))

    f = ler("p <-> q")
    r.append(marca("FND equivalente a p <-> q", confere(f, fnd(f), False)))

    r.append(marca("tautologia sem clausulas", fnc(ler("p | ~p")) == []))
    r.append(marca("contradicao sem termos", fnd(ler("p & ~p")) == []))

    r.append(marca("SAT encontra valoracao",
                   sat(fnc(ler("(p | q) & (~p | q) & (p | ~q)"))) is not None))
    r.append(marca("SAT recusa contradicao",
                   sat(fnc(ler("(p | q) & (~p | q) & (p | ~q) & (~p | ~q)"))) is None))

    r.append(marca("algebra: p <-> q e (p & q) | (~p & ~q)",
                   verifica(ler("p <-> q"), ler("(p & q) | (~p & ~q)"))[2]))
    r.append(marca("algebra: p & q e p | q",
                   not verifica(ler("p & q"), ler("p | q"))[2]))
    r.append(marca("algebra: p -> p e q -> q",
                   verifica(ler("p -> p"), ler("q -> q"))[2]))

    print()
    print("%d de %d ok" % (sum(r), len(r)))
    return 0 if all(r) else 1


if __name__ == "__main__":
    raise SystemExit(main())
