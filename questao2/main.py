"""Programa da Questao 2: traducao, deducao e consequencia logica."""

from consequencia import teorema1, teorema2
from deducao import deduzir, mostrar
from formula import texto
from traducao import traduz_argumento


def le_argumento():
    print("Premissas (linha vazia para terminar):")
    premissas = []
    while True:
        s = input("  ").strip()
        if not s:
            break
        premissas.append(s)
    conclusao = input("Conclusao: ").strip()
    return premissas, conclusao


def mostra_valores(v):
    return ", ".join("%s=%s" % (k, "V" if b else "F") for k, b in sorted(v.items()))


def main():
    premissas, conclusao = le_argumento()
    fs, fc, dic = traduz_argumento(premissas, conclusao)

    print()
    for i, f in enumerate(fs, 1):
        print("P%d: %s" % (i, texto(f)))
    print("C : %s" % texto(fc))
    print("Atomos:", ", ".join("%s = %s" % (k, v) for k, v in sorted(dic.items())))

    print()
    print("Deducao natural:")
    mostrar(deduzir(fs, fc))

    print()
    print("Consequencia logica:")
    f1, ok1, c1 = teorema1(fs, fc)
    f2, ok2, c2 = teorema2(fs, fc)
    print("  teorema 1:", "valido" if ok1 else "invalido")
    print("   ", texto(f1))
    if c1:
        print("    contraexemplo:", mostra_valores(c1))
    print("  teorema 2:", "valido" if ok2 else "invalido")
    print("   ", texto(f2))
    if c2:
        print("    contraexemplo:", mostra_valores(c2))
    print("  os teoremas concordam:", "sim" if ok1 == ok2 else "nao")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
