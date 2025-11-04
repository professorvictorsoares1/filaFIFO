# utils.py

def ler_str(msg: str) -> str:
    while True:
        s = input(msg).strip()
        if s:
            return s
        print("Entrada Vazia. Tente Novamente")

def ler_float_nao_negativo(msg: str) -> float:
    while True:
        v = input(msg).replace(",",".").strip()
        try:
            x = float(v)
            if x < 0:
                raise ValueError
            return x
        except ValueError:
            print("Digite um número real maior que 0")

def estimar_tempo_espera(tamanho_fila: int, tempo_medio_atendimento_min: float) -> float:
    return tempo_medio_atendimento_min * tamanho_fila
