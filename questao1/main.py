"""Menu da Questao 1.

1 - equivalencia: tabela-verdade e algebra
2 - FNC
3 - FND
4 - satisfatibilidade da FNC
"""

from algebra import etapas, mintermos, mostra, texto_mintermo
from formula import ler, variaveis
from normal import fnc, fnd, texto_fnc, texto_fnd
from sat import completa, sat
from tabela import equivalentes, imprimir_tabela


def pede_frase(rotulo):
    while True:
        s = input(rotulo).strip()
        if not s:
            print("  frase vazia")
            continue
        try:
            return ler(s)
        except (SyntaxError, ValueError) as e:
            print("  erro:", e)


def valores(v):
    return ", ".join("%s=%s" % (k, "V" if b else "F") for k, b in sorted(v.items()))


def equivalencia():
    a = pede_frase("Sentenca A: ")
    b = pede_frase("Sentenca B: ")

    print()
    imprimir_tabela(a)
    print()
    imprimir_tabela(b)

    ok, contra = equivalentes(a, b)
    print()
    print("Pela tabela:", "equivalentes" if ok else "nao equivalentes")
    if not ok:
        print("  contraexemplo:", valores(contra))

    print()
    print("Pela algebra:")
    vs = sorted(variaveis(a) | variaveis(b))
    pa, ta = etapas(a)
    pb, tb = etapas(b)
    ca = mintermos(ta, vs)
    cb = mintermos(tb, vs)
    mostra("A", a, pa, ca)
    mostra("B", b, pb, cb)
    if ca == cb:
        print("  equivalentes")
    else:
        print("  nao equivalentes")
        so_a = ca - cb
        so_b = cb - ca
        if so_a:
            print("  caso que satisfaz A e nao B:", texto_mintermo(next(iter(so_a))))
        if so_b:
            print("  caso que satisfaz B e nao A:", texto_mintermo(next(iter(so_b))))


def forma_normal(tipo):
    f = pede_frase("Sentenca: ")
    if tipo == "FNC":
        print("FNC:", texto_fnc(fnc(f)))
    else:
        print("FND:", texto_fnd(fnd(f)))


def satisfatibilidade():
    f = pede_frase("Sentenca: ")
    cs = fnc(f)
    print("FNC:", texto_fnc(cs))
    r = sat(cs)
    if r is None:
        print("Insatisfativel")
    else:
        print("Satisfativel com", valores(completa(cs, r)) or "(sem variaveis)")


def menu():
    print()
    print("1 - equivalencia")
    print("2 - FNC")
    print("3 - FND")
    print("4 - satisfatibilidade")
    print("0 - sair")


def main():
    while True:
        menu()
        opcao = input("Opcao: ").strip()
        if opcao == "0":
            break
        try:
            if opcao == "1":
                equivalencia()
            elif opcao == "2":
                forma_normal("FNC")
            elif opcao == "3":
                forma_normal("FND")
            elif opcao == "4":
                satisfatibilidade()
            else:
                print("opcao invalida")
        except (SyntaxError, ValueError) as e:
            print("erro:", e)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
