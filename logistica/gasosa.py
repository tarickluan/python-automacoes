def calcular_custo(distancia_ida, distancia_volta, consumo_por_km, preco_gasolina, fator_transito, dias_semana):
    litros_ida = distancia_ida / consumo_por_km
    litros_volta = (distancia_volta / consumo_por_km) * fator_transito
    custo_por_dia = (litros_ida + litros_volta) * preco_gasolina
    return custo_por_dia * dias_semana
def menu():
    print("Selecione o tipo de cálculo:")
    print("0 - Sair do script")
    print("1 - Cálculo Mensal")
    print("2 - Cálculo Semanal")
    print("3 - Cálculo Composto")
    print("4 - Alterar entradas gerais")
    escolha = input("Escolha uma opção (0/1/2/3/4): ")
    return escolha
def entradas_gerais():
    distancia_ida = float(input("Informe a distância de ida ao trabalho (em km): "))
    distancia_volta = float(input("Informe a distância de volta para casa (em km): "))
    consumo_por_km = float(input("Informe o consumo do carro em km por litro (sem trânsito): "))
    preco_gasolina = float(input("Informe o preço da gasolina por litro: "))
    fator_transito = float(input("Informe o fator de aumento de consumo devido ao trânsito (por exemplo, 1.2 para 20% a mais): "))
    return distancia_ida, distancia_volta, consumo_por_km, preco_gasolina, fator_transito

distancia_ida, distancia_volta, consumo_por_km, preco_gasolina, fator_transito = entradas_gerais()

while True:
    escolha = menu()

    if escolha == '1':
        dias_por_semana = int(input("Quantos dias por semana você faz o trajeto? "))
        custo_mensal = calcular_custo(distancia_ida, distancia_volta, consumo_por_km, preco_gasolina, fator_transito, dias_por_semana * 4)
        print(f"\nVocê gastará aproximadamente R${custo_mensal:.2f} por mês com gasolina.")
    
    elif escolha == '2':
        dias_por_semana = int(input("Quantos dias por semana você faz o trajeto? "))
        custo_semanal = calcular_custo(distancia_ida, distancia_volta, consumo_por_km, preco_gasolina, fator_transito, dias_por_semana)
        print(f"\nVocê gastará aproximadamente R${custo_semanal:.2f} por semana com gasolina.")
    
    elif escolha == '3':
        semanas_no_mes = int(input("Quantas semanas tem o mês? "))
        custo_total_mensal = 0
        for semana in range(1, semanas_no_mes + 1):
            dias_semana = int(input(f"Quantos dias você usará o carro na semana {semana}? "))
            custo_semanal = calcular_custo(distancia_ida, distancia_volta, consumo_por_km, preco_gasolina, fator_transito, dias_semana)
            print(f"\nO custo para a semana {semana} é de R${custo_semanal:.2f}")
            custo_total_mensal += custo_semanal
        print(f"\nO custo total do mês será de R${custo_total_mensal:.2f} com gasolina.")
    
    elif escolha == '4':
        distancia_ida, distancia_volta, consumo_por_km, preco_gasolina, fator_transito = entradas_gerais()  
    
    elif escolha == '0':
        print("Saindo do script.")
        break
        
    else:
        print("Opção inválida! Por favor, escolha 0, 1, 2, 3 ou 4.")
        
