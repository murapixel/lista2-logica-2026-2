"""Leitura de sentencas da logica proposicional.

Entrada em texto: ~, & (ou ^), |, ->, <-> e parenteses.
Por dentro a sentenca vira uma arvore.
"""

from dataclasses import dataclass


class Formula:
    pass


@dataclass(frozen=True)
class Var(Formula):
    nome: str


@dataclass(frozen=True)
class Nao(Formula):
    filho: Formula


@dataclass(frozen=True)
class Bin(Formula):
    op: str
    esq: Formula
    dir: Formula


SIMBOLOS = {
    "~": "NAO",
    "&": "E",
    "^": "E",
    "|": "OU",
    "(": "ABRE",
    ")": "FECHA",
}

NOMES = {
    "NAO": "~", "E": "&", "OU": "|", "IMP": "->", "BIC": "<->",
    "ABRE": "(", "FECHA": ")", "VAR": "variavel", "FIM": "fim",
}


def tokenizar(texto):
    tokens = []
    i = 0
    while i < len(texto):
        c = texto[i]
        if c.isspace():
            i += 1
        elif texto.startswith("<->", i):
            tokens.append(("BIC", "<->"))
            i += 3
        elif texto.startswith("->", i):
            tokens.append(("IMP", "->"))
            i += 2
        elif c in SIMBOLOS:
            tokens.append((SIMBOLOS[c], c))
            i += 1
        elif c.isalnum() or c == "_":
            j = i
            while j < len(texto) and (texto[j].isalnum() or texto[j] == "_"):
                j += 1
            tokens.append(("VAR", texto[i:j]))
            i = j
        else:
            raise ValueError("Caractere inesperado: " + ascii(c))
    tokens.append(("FIM", ""))
    return tokens


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def atual(self):
        if self.pos >= len(self.tokens):
            return "FIM"
        return self.tokens[self.pos][0]

    def come(self, tipo):
        if self.atual() != tipo:
            raise SyntaxError(
                "Esperava %s e achei %s" % (NOMES[tipo], NOMES[self.atual()])
            )
        tok = self.tokens[self.pos]
        self.pos += 1
        return tok

    def ler(self):
        f = self.bic()
        if self.atual() != "FIM":
            raise SyntaxError("Sobrou texto depois da sentenca")
        return f

    def bic(self):
        f = self.imp()
        while self.atual() == "BIC":
            self.come("BIC")
            f = Bin("<->", f, self.imp())
        return f

    def imp(self):
        f = self.ou()
        if self.atual() == "IMP":
            self.come("IMP")
            return Bin("->", f, self.imp())
        return f

    def ou(self):
        f = self.e()
        while self.atual() == "OU":
            self.come("OU")
            f = Bin("|", f, self.e())
        return f

    def e(self):
        f = self.nao()
        while self.atual() == "E":
            self.come("E")
            f = Bin("&", f, self.nao())
        return f

    def nao(self):
        if self.atual() == "NAO":
            self.come("NAO")
            return Nao(self.nao())
        return self.atomo()

    def atomo(self):
        if self.atual() == "VAR":
            return Var(self.come("VAR")[1])
        if self.atual() == "ABRE":
            self.come("ABRE")
            f = self.bic()
            self.come("FECHA")
            return f
        raise SyntaxError("Esperava variavel ou parenteses")


def ler(texto):
    return Parser(tokenizar(texto)).ler()


def texto(f):
    if isinstance(f, Var):
        return f.nome
    if isinstance(f, Nao):
        return "~" + texto(f.filho)
    return "(" + texto(f.esq) + " " + f.op + " " + texto(f.dir) + ")"


def rotulo(f):
    if isinstance(f, Var):
        return f.nome
    if isinstance(f, Nao):
        return "~"
    return f.op


def _ramos(f, prefixo):
    if isinstance(f, Nao):
        filhos = [f.filho]
    elif isinstance(f, Bin):
        filhos = [f.esq, f.dir]
    else:
        filhos = []
    for i, g in enumerate(filhos):
        ultimo = i == len(filhos) - 1
        print(prefixo + ("`-- " if ultimo else "|-- ") + rotulo(g))
        _ramos(g, prefixo + ("    " if ultimo else "|   "))


def imprimir_arvore(f):
    print(rotulo(f))
    _ramos(f, "")


def variaveis(f):
    if isinstance(f, Var):
        return {f.nome}
    if isinstance(f, Nao):
        return variaveis(f.filho)
    return variaveis(f.esq) | variaveis(f.dir)


def avaliar(f, valoracao):
    if isinstance(f, Var):
        return valoracao[f.nome]
    if isinstance(f, Nao):
        return not avaliar(f.filho, valoracao)
    a = avaliar(f.esq, valoracao)
    b = avaliar(f.dir, valoracao)
    if f.op == "&":
        return a and b
    if f.op == "|":
        return a or b
    if f.op == "->":
        return (not a) or b
    return a == b


if __name__ == "__main__":
    exemplos = ["~(p ^ q) -> r", "p & q | r", "p -> q -> r"]
    for s in exemplos:
        print(s, "=>", texto(ler(s)))
    print()
    imprimir_arvore(ler("~(p ^ q) -> r"))
