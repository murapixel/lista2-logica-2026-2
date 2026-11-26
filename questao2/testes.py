"""Casos fixos da Questao 2."""

from consequencia import teorema1, teorema2
from deducao import deduzir
from formula import ler, texto
from traducao import traduz_argumento


def marca(nome, condicao):
    print(("ok    " if condicao else "FALHA ") + nome)
    return bool(condicao)


def main():
    r = []

    fs, fc, dic = traduz_argumento(
        ["se estudo, então passo na prova", "não passo na prova"],
        "não estudo",
    )
    r.append(marca("traducao usa um atomo para 'passo na prova'",
                   len(dic) == 2 and texto(fc) == "~p"))

    r.append(marca("MT prova ~p", deduzir(fs, fc) is not None))

    r.append(marca("contrapositiva nao sai pelas seis regras",
                   deduzir([ler("p -> q")], ler("~q -> ~p")) is None))

    r.append(marca("teorema 1 aceita a contrapositiva",
                   teorema1([ler("p -> q")], ler("~q -> ~p"))[1]))
    r.append(marca("teorema 2 aceita a contrapositiva",
                   teorema2([ler("p -> q")], ler("~q -> ~p"))[1]))

    f1, ok1, c1 = teorema1([ler("p -> q"), ler("q")], ler("p"))
    f2, ok2, c2 = teorema2([ler("p -> q"), ler("q")], ler("p"))
    r.append(marca("teorema 1 rejeita p -> q, q | p", not ok1))
    r.append(marca("teorema 2 rejeita p -> q, q | p", not ok2))
    r.append(marca("os dois contraexemplos coincidem", c1 == c2))

    print()
    print("%d de %d ok" % (sum(r), len(r)))
    return 0 if all(r) else 1


if __name__ == "__main__":
    raise SystemExit(main())
