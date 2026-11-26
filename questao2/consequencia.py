"""Consequencia logica pelos dois teoremas."""

from itertools import product

from formula import Bin, Nao, avaliar, texto, variaveis


def conjuncao(formulas):
    if not formulas:
        return None
    f = formulas[0]
    for g in formulas[1:]:
        f = Bin("&", f, g)
    return f


def combinacoes(vs):
    for valores in product([False, True], repeat=len(vs)):
        yield dict(zip(vs, valores))


def tautologica(f):
    vs = sorted(variaveis(f))
    for val in combinacoes(vs):
        if not avaliar(f, val):
            return False, val
    return True, None


def teorema1(premissas, conclusao):
    """Valido quando a implicacao das premissas para a conclusao e tautologica."""
    antecedente = conjuncao(premissas)
    f = Bin("->", antecedente, conclusao) if antecedente is not None else conclusao
    ok, contra = tautologica(f)
    return f, ok, contra


def teorema2(premissas, conclusao):
    """Valido quando premissas e negacao da conclusao sao insatisfatveis."""
    antecedente = conjuncao(premissas)
    f = Bin("&", antecedente, Nao(conclusao)) if antecedente is not None else Nao(conclusao)
    for val in combinacoes(sorted(variaveis(f))):
        if avaliar(f, val):
            return f, False, val
    return f, True, None


if __name__ == "__main__":
    from formula import ler

    casos = [
        (["p -> q", "q -> r", "~r"], "~p"),
        (["p | q", "~p"], "q"),
        (["p -> q", "q"], "p"),
    ]
    for premissas, conclusao in casos:
        ps = [ler(s) for s in premissas]
        c = ler(conclusao)
        f1, ok1, contra1 = teorema1(ps, c)
        f2, ok2, contra2 = teorema2(ps, c)
        print("argumento:", ", ".join(premissas), "|", conclusao)
        print("  teorema 1:", texto(f1))
        print("  valido:", ok1, "| contraexemplo:", contra1)
        print("  teorema 2:", texto(f2))
        print("  valido:", ok2, "| contraexemplo:", contra2)
        print()
