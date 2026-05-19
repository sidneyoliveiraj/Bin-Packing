itens = [4, 8, 1, 4, 2, 7]
capacidade_caixa = 10


def first_fit_decreasing(itens, capacidade_caixa):
    # ordena do maior pro menor pra encaixar os grandes primeiro
    itens_ordenados = sorted(itens, reverse=True)
    caixas = []

    for item in itens_ordenados:
        colocado = False
        # tenta encaixar na primeira caixa que ainda tem espaço
        for caixa in caixas:
            if sum(caixa) + item <= capacidade_caixa:
                caixa.append(item)
                colocado = True
                break
        # se nenhuma caixa coube, abre uma nova
        if not colocado:
            caixas.append([item])

    return caixas


def mostrar_resultado(itens, capacidade_caixa, caixas):
    print("Itens:", itens)
    print("Capacidade das caixas:", capacidade_caixa)
    print()
    print("Distribuição:")
    for i, caixa in enumerate(caixas, start=1):
        usado = sum(caixa)
        restante = capacidade_caixa - usado
        print(f"  Caixa {i}: {caixa} | usado: {usado} | restante: {restante}")
    print()
    print("Total de caixas utilizadas:", len(caixas))


caixas = first_fit_decreasing(itens, capacidade_caixa)
mostrar_resultado(itens, capacidade_caixa, caixas)