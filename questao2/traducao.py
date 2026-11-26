"""Traducao de frases simples de portugues para formulas proposicionais."""

from formula import Bin, Nao, Var, texto

LETRAS = "pqrstuvwxyz"
PRONOMES = ("eu ", "tu ", "ele ", "ela ", "nós ", "vós ", "eles ", "elas ")


def normaliza(frase):
    s = frase.strip().lower()
    s = s.rstrip(".!?;")
    return " ".join(s.split())


def nome_atomo(nome):
    for p in PRONOMES:
        if nome.startswith(p):
            return nome[len(p):]
    return nome


class Tradutor:
    def __init__(self):
        self.mapa = {}

    def variavel(self, nome):
        nome = nome_atomo(nome)
        if nome not in self.mapa:
            n = len(self.mapa)
            letra = LETRAS[n] if n < len(LETRAS) else "p%d" % (n - len(LETRAS) + 1)
            self.mapa[nome] = letra
        return Var(self.mapa[nome])

    def traduz(self, frase):
        s = normaliza(frase)
        if " se e somente se " in s:
            a, b = s.split(" se e somente se ", 1)
            return Bin("<->", self.traduz(a), self.traduz(b))
        if s.startswith("se ") and " então " in s:
            a, b = s[3:].split(" então ", 1)
            return Bin("->", self.traduz(a.rstrip(",")), self.traduz(b))
        if s.startswith("se ") and "," in s:
            a, b = s[3:].split(",", 1)
            return Bin("->", self.traduz(a), self.traduz(b))
        if " ou " in s:
            a, b = s.split(" ou ", 1)
            return Bin("|", self.traduz(a), self.traduz(b))
        if " e " in s:
            a, b = s.split(" e ", 1)
            return Bin("&", self.traduz(a), self.traduz(b))
        if s.startswith("não "):
            return Nao(self.traduz(s[4:]))
        return self.variavel(s)

    def dicionario(self):
        return {v: k for k, v in self.mapa.items()}


def traduz_argumento(premissas, conclusao):
    t = Tradutor()
    fs = [t.traduz(p) for p in premissas]
    fc = t.traduz(conclusao)
    return fs, fc, t.dicionario()


if __name__ == "__main__":
    premissas = [
        "se eu estudo, então passo na prova",
        "se passo na prova, então fico feliz",
        "não fico feliz",
    ]
    fs, fc, dic = traduz_argumento(premissas, "não estudo")
    for f in fs:
        print(texto(f))
    print("logo", texto(fc))
    print(dic)
    print()
    print(texto(Tradutor().traduz("se não chove, então faz sol")))
