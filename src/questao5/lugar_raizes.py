import control as ctrl
import matplotlib.pyplot as plt
import numpy as np

# ==========================================
# 1. Definição do Sistema
# ==========================================
# Planta: Gp(s) = 500 / s(4s + 1) -> Denominador: 4s^2 + s
K_planta = 500
Gp = ctrl.TransferFunction([K_planta], [4, 1, 0])

# ==========================================
# 2. Configuração do Controlador PD
# ==========================================
# O Controlador PD é C(s) = Kc(1 + Td*s).
# No LGR, variamos o ganho 'Kc' de 0 a infinito.
# Portanto, fixamos a parte dinâmica (1 + Td*s) e plotamos o LGR para ela.

# --- PARÂMETRO PARA VOCÊ AJUSTAR ---
Td = 5.0  # Tempo Derivativo (em meses)
# -----------------------------------

# O termo (1 + Td*s) adiciona um ZERO em s = -1/Td
# Exemplo: Se Td=2, o zero fica em -0.5.
C_pd_dinamica = ctrl.TransferFunction([Td, 1], [1]) 

# Malha Aberta (L = C_sem_ganho * Gp)
L = C_pd_dinamica * Gp

print(f"=== Configuração do LGR ===")
print(f"Tempo Derivativo (Td): {Td}")
print(f"Zero do Controlador: {-1/Td:.4f}")
print(f"Função de Malha Aberta L(s):\n{L}")

# ==========================================
# 3. Plotagem do Lugar das Raízes
# ==========================================
plt.figure(figsize=(10, 7))

# --- CORREÇÃO AQUI ---
# Removemos "rlist, klist ="
# O comando root_locus já plota automaticamente.
ctrl.root_locus(L, grid=True)

# --- Destaques no Gráfico ---
# Marcar a posição do ZERO do controlador (Quadrado Vermelho)
zero_pos = -1/Td
plt.plot(zero_pos, 0, 'rs', markersize=8, label=f'Zero do PD (z={zero_pos:.2f})')

# Marcar os POLOS da planta (Xis Azul) - Polos em 0 e -0.25
plt.plot([0, -0.25], [0, 0], 'bx', markersize=8, label='Polos da Planta')

plt.title(f"Lugar das Raízes - Controlador PD (Td={Td})")
plt.xlabel("Eixo Real (Amortecimento $\sigma$)")
plt.ylabel("Eixo Imaginário (Frequência $j\omega$)")
plt.legend()

plt.show()