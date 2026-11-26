"""Formas normais FNC e FND.

Na FNC cada bloco e uma clausula (OU de literais) e os blocos sao ligados por E.
Na FND cada bloco e um termo (E de literais) e os blocos sao ligados por OU.
"""

from itertools import product

from formula import Bin, Nao, Var, avaliar, ler, variaveis


def sem_bic(f):
    if isinstance(f, Var):
        return f
    if isinstance(f, Nao):
        return Nao(sem_bic(f.filho))
    a = sem_bic(f.esq)
    b = sem_bic(f.dir)
    if f.op == "<->":
        return Bin("&", Bin("->", a, b), Bin("->", b, a))
    return Bin(f.op, a, b)


def sem_imp(f):
    if isinstance(f, Var):
        return f
    if isinstance(f, Nao):
        return Nao(sem_imp(f.filho))
    a = sem_imp(f.esq)
    b = sem_imp(f.dir)
    if f.op == "->":
        return Bin("|", Nao(a), b)
    return Bin(f.op, a, b)


def empurra_nao(f, negado=False):
    if isinstance(f, Var):
        return Nao(f) if negado else f
    if isinstance(f, Nao):
        return empurra_nao(f.filho, not negado)
    a = empurra_nao(f.esq, negado)
    b = empurra_nao(f.dir, negado)
    if negado:
        op = "|" if f.op == "&" else "&"
    else:
        op = f.op
    return Bin(op, a, b)


def blocos(f, externo, interno):
    if isinstance(f, Var):
        return [[(f.nome, True)]]
    if isinstance(f, Nao):
        return [[(f.filho.nome, False)]]
    if f.op == externo:
        return blocos(f.esq, externo, interno) + blocos(f.dir, externo, interno)
    if f.op == interno:
        esq = blocos(f.esq, externo, interno)
        dir = blocos(f.dir, externo, interno)
        return [a + b for a in esq for b in dir]
    raise ValueError("sobrou conectivo: " + f.op)


def simplifica(blocos):
    saida = []
    vistos = set()
    for bloco in blocos:
        lits = []
        marca = set()
        descarta = False
        for lit in bloco:
            if (lit[0], not lit[1]) in marca:
                descarta = True
                break
            if lit not in marca:
                marca.add(lit)
                lits.append(lit)
        if descarta:
            continue
        chave = tuple(sorted(lits))
        if chave in vistos:
            continue
        vistos.add(chave)
        saida.append(lits)
    return saida


def fnc(f):
    return simplifica(blocos(empurra_nao(sem_imp(sem_bic(f))), "&", "|"))


def fnd(f):
    return simplifica(blocos(empurra_nao(sem_imp(sem_bic(f))), "|", "&"))


def texto_bloco(b, conector):
    return (" " + conector + " ").join(nome if pos else "~" + nome for nome, pos in b)


def _texto(blocos, conector, vazio):
    if not blocos:
        return vazio
    partes = []
    for b in blocos:
        s = texto_bloco(b, conector)
        partes.append(s if len(b) == 1 else "(" + s + ")")
    return (" " + ("&" if conector == "|" else "|") + " ").join(partes)


def texto_fnc(cs):
    return _texto(cs, "|", "V (tautologia)")


def texto_fnd(ts):
    return _texto(ts, "&", "F (contradicao)")


def avalia_blocos(blocos, valoracao, eh_fnc):
    def bloco(b):
        valores = [valoracao[n] if pos else not valoracao[n] for n, pos in b]
        return any(valores) if eh_fnc else all(valores)

    if eh_fnc:
        return all(bloco(b) for b in blocos)
    return any(bloco(b) for b in blocos) if blocos else False


def confere(f, blocos, eh_fnc):
    vs = sorted(variaveis(f))
    for valores in product([False, True], repeat=len(vs)):
        val = dict(zip(vs, valores))
        if avaliar(f, val) != avalia_blocos(blocos, val, eh_fnc):
            return False
    return True


if __name__ == "__main__":
    exemplos = ["~(p & q) -> r", "(p | q) -> r", "p <-> q", "p & ~p"]
    for s in exemplos:
        f = ler(s)
        cs = fnc(f)
        ts = fnd(f)
        print(s)
        print("   FNC:", texto_fnc(cs))
        print("   FND:", texto_fnd(ts))
        print("   conferem:", confere(f, cs, True), confere(f, ts, False))
