import matplotlib.pyplot as plt
import control as ct
import numpy as np

# --- 1. Definição do Sistema (Nosso Exercício) ---

# Parâmetros da Planta: Gp(s) = 500 / (s(4s + 1)) = 500 / (4s^2 + s)
# Numerador: 500
# Denominador: 4s^2 + 1s + 0
K_planta = 500
num_gp = [K_planta]
den_gp = [4, 1, 0]
Gp = ct.TransferFunction(num_gp, den_gp)

# Parâmetro do Controlador Proporcional (Calculado na Letra C/D)
# Kc = 0.00035 (Para ~10% de Sobressinal)
Kc = 0.00035
C = ct.TransferFunction([Kc], [1])

# Função de Transferência de Malha Aberta (L = C * Gp)
# É esta função que analisamos no Bode para ver estabilidade!
L = C * Gp

print("Sistema a ser plotado (Malha Aberta):")
print("\nL(s) = C(s)*Gp(s) = ", L)

# --- 2. Geração do Gráfico de Bode ---

plt.figure(1, figsize=(10, 7))

# Plotagem usando o estilo que você gostou
# dB=True: Magnitude em Decibéis
# Hz=False: Frequência em rad/s (padrão de engenharia de controle)
# omega_limits: Focamos onde a ação acontece (0.01 a 10 rad/s é suficiente para esse sistema lento)
# margins=True: Já mostra os pontos de margem no gráfico (se sua versão suportar)
ct.bode(L, dB=True, Hz=False, omega_limits=(0.01, 10), grid=True, margins=True)

plt.suptitle(f'Diagrama de Bode - Controle P (Kc={Kc})', fontsize=14)

# Ajuste fino para não cortar textos
plt.tight_layout(rect=[0, 0.03, 1, 0.95])

# --- 3. Extra: Imprimir os valores exatos no terminal ---
gm, pm, wg, wp = ct.margin(L)
print("\n=== Relatório de Margens ===")
print(f"Margem de Fase (PM): {pm:.2f} graus na frequência {wp:.4f} rad/s")
print(f"Margem de Ganho (GM): {gm} (Infinita)")

plt.show()