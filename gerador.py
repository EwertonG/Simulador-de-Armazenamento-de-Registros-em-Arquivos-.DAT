from faker import Faker
import random
import string

fake = Faker("pt_BR")

cursos = [
    "Sistemas de Informação",
    "Engenharia de Computação",
    "Engenharia Elétrica",
    "Engenharia de Produção"
]

def gerar_matricula():
    letras = ''.join(random.choices(string.ascii_uppercase, k=3))
    numeros = ''.join(random.choices(string.digits, k=6))
    return letras + numeros

def gerar_CA():
    return round(random.uniform(0, 10), 2)

def gerar_registro():
    return {
        "matricula": gerar_matricula(),
        "nome": fake.name(),
        "cpf": fake.cpf(),
        "curso": random.choice(cursos),
        "mae": fake.name_female(),
        "pai": fake.name_male(),
        "ano": fake.year(),
        "ca": gerar_CA()
    }

def tamanho_registro_fixo():
    return 9 + 50 + 11 + 30 + 30 + 30 + 4 + 4

def formatar_fixo(reg):
    def pad(s, size):
        return s.ljust(size, "#")[:size]

    return (
        pad(reg["matricula"], 9) +
        pad(reg["nome"], 50) +
        pad(reg["cpf"], 11) +
        pad(reg["curso"], 30) +
        pad(reg["mae"], 30) +
        pad(reg["pai"], 30) +
        pad(str(reg["ano"]), 4) +
        pad(str(reg["ca"]), 4)
    ).encode()

def tamanho_variavel(reg):
    texto = (
        reg["matricula"] + "|" +
        reg["nome"] + "|" +
        reg["cpf"] + "|" +
        reg["curso"] + "|" +
        reg["mae"] + "|" +
        reg["pai"] + "|" +
        str(reg["ano"]) + "|" +
        str(reg["ca"])
    )
    return len(texto.encode())

def formatar_variavel(reg):
    texto = (
        reg["matricula"] + "|" +
        reg["nome"] + "|" +
        reg["cpf"] + "|" +
        reg["curso"] + "|" +
        reg["mae"] + "|" +
        reg["pai"] + "|" +
        str(reg["ano"]) + "|" +
        str(reg["ca"])
    )
    return texto.encode()