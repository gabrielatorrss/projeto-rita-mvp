# RN05 - limite de carga
CAPACIDADE_MAXIMA = 2000  # kg (caminhão de 2 t)

# RN03 - taxa da plataforma
TAXA_RITA = 0.10  # 10% do frete

# Tipos de carga aceitos
TIPOS_CARGA = ("hortaliças", "frutas", "mandioca", "grãos", "outro")

# RN01 - TUPLA com as faixas de peso: (peso máximo, veículo, valor por km)
FAIXAS_VEICULO = (
    (500, "Pequeno", 1.50),
    (1500, "Médio", 2.25),
    (2000, "Grande", 3.00),
)

# RN04 - TUPLA com a prioridade de cada carga: (carga, prioridade, mensagem)
PRIORIDADES = (
    ("hortaliças", "Alta", "Escoe o quanto antes."),
    ("frutas", "Alta", "Escoe o quanto antes."),
    ("mandioca", "Média", "Programe o escoamento nos próximos dias."),
    ("grãos", "Baixa", "Acompanhe a data de escoamento."),
    ("outro", "Baixa", "Acompanhe a data de escoamento."),
)


def definir_veiculo(peso):
    """RN01: devolve (nome do veículo, valor por km) conforme o peso."""
    for limite, nome, valor_km in FAIXAS_VEICULO:
        if peso <= limite:
            return nome, valor_km
    return None, 0


def calcular_frete(distancia, valor_km):
    """RN02: frete = distância x valor por km."""
    return round(distancia * valor_km, 2)


def calcular_taxa(frete):
    """RN03: taxa da RITA = 10% do frete."""
    return round(frete * TAXA_RITA, 2)


def definir_prioridade(carga):
    """RN04: devolve (prioridade, mensagem) conforme o tipo de carga."""
    for tipo, prioridade, mensagem in PRIORIDADES:
        if tipo == carga:
            return prioridade, mensagem
    return "Baixa", "Acompanhe a data de escoamento."


def calcular_pedido(pedido):
    """Preenche no pedido: veículo, frete, taxa, prioridade e mensagem.
    Use no cadastro e depois de cada atualização."""
    veiculo, valor_km = definir_veiculo(pedido["peso_kg"])
    frete = calcular_frete(pedido["distancia_km"], valor_km)
    prioridade, mensagem = definir_prioridade(pedido["carga"])

    pedido["veiculo"] = veiculo
    pedido["frete"] = frete
    pedido["taxa"] = calcular_taxa(frete)
    pedido["prioridade"] = prioridade
    pedido["mensagem"] = mensagem
    return pedido
