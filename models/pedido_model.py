# RN05 - Peso máximo que um pedido pode ter
CAPACIDADE_MAXIMA = 2000  # em quilos (o caminhão leva até 2 toneladas)

# RN03 - Parte do frete que fica com a RITA
TAXA_RITA = 0.10  # 0.10 é o mesmo que 10%

# Cargas que podem ser escolhidas no cadastro
TIPOS_CARGA = ("hortaliças", "frutas", "mandioca", "grãos", "outro")

# RN01 - Tabela de veículos: (peso até, nome do veículo, preço por km)
FAIXAS_VEICULO = (
    (500, "Pequeno", 1.50),
    (1500, "Médio", 2.25),
    (2000, "Grande", 3.00),
)

# RN04 - Tabela de urgência: (carga, prioridade, aviso para o agricultor)
PRIORIDADES = (
    ("hortaliças", "Alta", "Escoe o quanto antes."),
    ("frutas", "Alta", "Escoe o quanto antes."),
    ("mandioca", "Média", "Programe o escoamento nos próximos dias."),
    ("grãos", "Baixa", "Acompanhe a data de escoamento."),
    ("outro", "Baixa", "Acompanhe a data de escoamento."),
)


def definir_veiculo(peso):
    """RN01: olha o peso e escolhe o veículo e o preço por km."""
    for limite, nome, valor_km in FAIXAS_VEICULO:
        if peso <= limite:
            return nome, valor_km
    return None, 0


def calcular_frete(distancia, valor_km):
    """RN02: calcula o frete (distância vezes o preço por km)."""
    return round(distancia * valor_km, 2)


def calcular_taxa(frete):
    """RN03: calcula a parte da RITA (10% do frete)."""
    return round(frete * TAXA_RITA, 2)


def definir_prioridade(carga):
    """RN04: olha o tipo de carga e informa a prioridade e o aviso."""
    for tipo, prioridade, mensagem in PRIORIDADES:
        if tipo == carga:
            return prioridade, mensagem
    return "Baixa", "Acompanhe a data de escoamento."


def calcular_pedido(pedido):
    """Junta todas as regras e completa o pedido com os resultados.
    É usada ao cadastrar e ao atualizar um pedido."""
    veiculo, valor_km = definir_veiculo(pedido["peso_kg"])
    frete = calcular_frete(pedido["distancia_km"], valor_km)
    prioridade, mensagem = definir_prioridade(pedido["carga"])

    pedido["veiculo"] = veiculo
    pedido["frete"] = frete
    pedido["taxa"] = calcular_taxa(frete)
    pedido["prioridade"] = prioridade
    pedido["mensagem"] = mensagem
    return pedido