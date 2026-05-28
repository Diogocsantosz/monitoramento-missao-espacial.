import random

LIMITES = {
    "temp_min": -50.0, "temp_max": 120.0,
    "energia_min": 20.0,
    "oxigenio_min": 15.0,
    "latencia_max": 500.0,
    "comunicacao_ok": 1
}
def simular_ciclo(id_ciclo):
    temperatura = round(random.uniform(-60.0, 130.0), 2)
    comunicacao = random.choice([0,1])
    energia = round(random.uniform(10.0, 100.0), 2)
    oxigenio = round(random.uniform(10.0, 100.0), 2)
    latencia = round(random.uniform(20.0, 600.0), 2)

    return [id_ciclo, temperatura, comunicacao, energia, oxigenio, latencia]

def verificar_alertas(ciclo):
    id_c, temp, com, energ, oxig, lat, = ciclo
    alertas = []

    if temp < LIMITES["temp_min"] or temp > LIMITES["temp_max"]:
        alertas.append(f"[alerta] Temperatura Crítica: {temp}°C")

    return alertas

def calcular_risco_operacional(total_alertas, total_ciclos):
    if total_ciclos == 0:
        return 0.0
    fator_risco = (total_alertas / (total_ciclos * 5)) * 100
    return min(round(fator_risco, 2), 100.0)

def main():
    matriz_missao = []
    total_alertas = 0
    num_ciclos = 10

    for i in range(1, num_ciclos + 1):
        dados_ciclo = simular_ciclo(i)
        matriz_missao.append(dados_ciclo)


# GERAR RELATORIO
def gerar_relatorio(matriz_missao, total_alertas):  # <- Ajustado para 2 parâmetros
    print("\n" + "=" * 50)
    print("        RELATÓRIO FINAL DA MISSÃO ESPACIAL")
    print("=" * 50)

    total_ciclos = len(matriz_missao)
    risco = calcular_risco_operacional(total_alertas, total_ciclos)  # <- Nome corrigido com 'l'

    print(f"Total de Ciclos Monitorados: {total_ciclos}")
    print(f"Total de Ocorrências / Alertas: {total_alertas}")
    print(f"Risco Operacional Calculado: {risco}%")

    print("Status da da Missão: ", end="")
    if risco < 15:
        print("Nominal (Seguro)")
    elif risco < 40:
        print("Alerta (Atenção operacional)")
    else:
        print("CRÍTICO (Intervenção Necessária)")
    print("=" * 50)


def main():
    print("Iniciando Sistema de monitoramento Espacial...")

    matriz_missao = []
    total_alertas = 0
    num_ciclos = 10

    for i in range(1, num_ciclos + 1):
        print(f"\n--- Lendo Telemetria do Ciclo {i} ---")

        dados_ciclo = simular_ciclo(i)
        matriz_missao.append(dados_ciclo)

        _, t, c, e, o, l = dados_ciclo
        status_com = "OK" if c == 1 else "FALHA"
        print(f"Temp: {t}°C | Com: {status_com} | Energ: {e}% | Oxig: {o}% | Lat: {l}ms")

        alertas_ciclo = verificar_alertas(dados_ciclo)

        if alertas_ciclo:
            for alerta in alertas_ciclo:
                print(alerta)
                total_alertas += 1
        else:
            print("Parametros dentro da normalidade operacional.")

    gerar_relatorio(matriz_missao, total_alertas)  # <- Vai funcionar perfeitamente aqui


if __name__ == "__main__":
    main()