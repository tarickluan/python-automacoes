def calcular_frete(distancia_km, pontos_entrega=1):
    tarifa_minima = 8.30
    tarifa_por_km = 1.10
    distancia_inicial = 3.0
    frete = tarifa_minima

    # Verifica se a distância ultrapassa a tarifa mínima
    if distancia_km > distancia_inicial:
        frete += (distancia_km - distancia_inicial) * tarifa_por_km
    
    # Acrescenta o custo dos pontos de entrega adicionais
    if pontos_entrega > 1:
        frete += (pontos_entrega - 1) * tarifa_por_km
    
    return frete

distancia_km_decimal = 86.8  # Distância em KM com ponto
pontos_entrega_decimal = 10  # Número de pontos de entrega
valor_frete_decimal = calcular_frete(distancia_km_decimal, pontos_entrega_decimal)

print(f"O valor total do frete é: R${valor_frete_decimal:.2f}")
