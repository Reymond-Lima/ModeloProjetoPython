# ===========================
# Exercício 01
# ===========================

class Retangulo:
    def __init__(self, comprimento, largura):
        self.comprimento = comprimento
        self.largura = largura

    def area(self):
        return self.comprimento * self.largura

    def perimetro(self):
        return 2 * (self.comprimento + self.largura)


r = Retangulo(10, 5)

print("Exercício 01")
print("Área:", r.area())
print("Perímetro:", r.perimetro())


# ===========================
# Exercício 02
# ===========================

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def exibir_informacoes(self):
        return f"Nome: {self.nome}\nIdade: {self.idade}"


p = Pessoa("João", 18)

print("\nExercício 02")
print(p.exibir_informacoes())


# ===========================
# Exercício 03
# ===========================

class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def valorTotal(self):
        return self.preco * self.quantidade


produto = Produto("Mouse", 80, 10)

print("\nExercício 03")
print("Valor total do estoque:", produto.valorTotal())


# ===========================
# Exercício 04
# ===========================

class ContaBancaria:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print("Saque realizado.")
        else:
            print("Saldo insuficiente.")


conta = ContaBancaria(500)

conta.depositar(200)
conta.sacar(300)
conta.sacar(500)

print("\nExercício 04")
print("Saldo:", conta.saldo)


# ===========================
# Exercício 05
# ===========================

class Aluno:
    def __init__(self, matricula, nome, prova1, prova2, trabalho):
        self.matricula = matricula
        self.nome = nome
        self.prova1 = prova1
        self.prova2 = prova2
        self.trabalho = trabalho

    def media(self):
        return (self.prova1 * 2.5 + self.prova2 * 2.5 + self.trabalho * 2) / 7

    def notaFinal(self):
        media = self.media()

        if media >= 7:
            return 0
        else:
            return 7 - media


aluno = Aluno(1, "Maria", 6, 8, 7)

print("\nExercício 05")
print("Média:", aluno.media())
print("Precisa na final:", aluno.notaFinal())


# ===========================
# Exercício 06
# ===========================

class PessoaCompleta:
    def __init__(self, nome, idade, peso, altura):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura

    def envelhecer(self, anos):
        for i in range(anos):
            if self.idade < 21:
                self.altura += 0.08
            self.idade += 1

    def engordar(self, kg):
        self.peso += kg

    def emagrecer(self, kg):
        self.peso -= kg

    def crescer(self, metros):
        self.altura += metros


pessoa = PessoaCompleta("Carlos", 18, 70, 1.75)

pessoa.envelhecer(2)
pessoa.engordar(5)
pessoa.emagrecer(2)
pessoa.crescer(0.02)

print("\nExercício 06")
print("Idade:", pessoa.idade)
print("Peso:", pessoa.peso)
print("Altura:", pessoa.altura)


# ===========================
# Exercício 07
# ===========================

class ContaInvestimento:
    def __init__(self, saldo, taxa_juros):
        self.saldo = saldo
        self.taxa_juros = taxa_juros

    def adicione_juros(self):
        self.saldo += self.saldo * (self.taxa_juros / 100)


investimento = ContaInvestimento(1000, 10)

for i in range(5):
    investimento.adicione_juros()

print("\nExercício 07")
print("Saldo final:", investimento.saldo)


# ===========================
# Exercício 08
# ===========================

class BombaCombustivel:
    def __init__(self, tipo_combustivel, valor_litro, quantidade_combustivel):
        self.tipo_combustivel = tipo_combustivel
        self.valor_litro = valor_litro
        self.quantidade_combustivel = quantidade_combustivel

    def abastecer_por_valor(self, valor):
        litros = valor / self.valor_litro

        if litros <= self.quantidade_combustivel:
            self.quantidade_combustivel -= litros
            print("Litros abastecidos:", litros)
        else:
            print("Combustível insuficiente.")

    def abastecer_por_litro(self, litros):
        if litros <= self.quantidade_combustivel:
            valor = litros * self.valor_litro
            self.quantidade_combustivel -= litros
            print("Valor a pagar: R$", valor)
        else:
            print("Combustível insuficiente.")

    def alterar_valor(self, novo_valor):
        self.valor_litro = novo_valor

    def alterar_combustivel(self, novo_tipo):
        self.tipo_combustivel = novo_tipo

    def alterar_quantidade_combustivel(self, nova_quantidade):
        self.quantidade_combustivel = nova_quantidade


bomba = BombaCombustivel("Gasolina", 6.50, 1000)

print("\nExercício 08")
bomba.abastecer_por_valor(65)
bomba.abastecer_por_litro(20)


# ===========================
# Exercício 09
# ===========================

class Usuario:
    def __init__(self, usuario, senha):
        self.usuario = usuario
        self.senha = senha

    def verifica_senha(self, senha):
        return senha == self.senha


usuario = Usuario("admin", "123456")

print("\nExercício 09")
print(usuario.verifica_senha("123456"))
print(usuario.verifica_senha("senha"))


# ===========================
# Exercício 10
# ===========================

class Temperatura:
    def __init__(self, celsius):
        self.celsius = celsius

    def celsius_fahrenheit(self):
        return (self.celsius * 9 / 5) + 32

    def celsius_kelvin(self):
        return self.celsius + 273.15


temperatura = Temperatura(25)

print("\nExercício 10")
print("Fahrenheit:", temperatura.celsius_fahrenheit())
print("Kelvin:", temperatura.celsius_kelvin())