from datetime import datetime

from models.pedido_model import TIPOS_CARGA, CAPACIDADE_MAXIMA


def ler_texto(mensagem):
    """Texto obrigatório (não pode ficar vazio)."""
    while True:
        valor = input(mensagem).strip()
        if valor != "":
            return valor
        print("Campo obrigatório. Tente novamente.")


def ler_numero(mensagem, maximo=None):
    """Número maior que zero (aceita vírgula). 'maximo' é opcional."""
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Digite um número válido.")
            continue

        if valor <= 0:
            print("O valor deve ser maior que zero.")
        elif maximo is not None and valor > maximo:
            print(f"O valor máximo é {maximo:g}.")
        else:
            return valor


def ler_peso(mensagem):
    """RN05: peso em kg, não pode passar da capacidade do caminhão."""
    return ler_numero(mensagem, CAPACIDADE_MAXIMA)


def ler_inteiro(mensagem):
    """Número inteiro (usado para escolher o ID)."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite apenas números inteiros.")


def ler_tipo_carga():
    """Mostra as opções e devolve o tipo de carga escolhido."""
    print("Tipo de carga:")
    for numero, tipo in enumerate(TIPOS_CARGA, 1):
        print(f"  {numero} - {tipo}")

    while True:
        try:
            escolha = int(input("Escolha o número: "))
        except ValueError:
            print("Digite apenas o número.")
            continue

        if 1 <= escolha <= len(TIPOS_CARGA):
            return TIPOS_CARGA[escolha - 1]
        print("Número fora da lista.")


def ler_data(mensagem):
    """RN06: data no formato DD/MM/AAAA e não pode ser anterior a hoje."""
    while True:
        texto = input(mensagem).strip()

        try:
            data = datetime.strptime(texto, "%d/%m/%Y")
        except ValueError:
            print("Data inválida. Use o formato DD/MM/AAAA.")
            continue

        if data.date() < datetime.now().date():
            print("A data não pode ser anterior a hoje.")
        else:
            return texto
