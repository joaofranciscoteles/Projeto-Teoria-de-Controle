import numpy as np
import matplotlib.pyplot as plt
import control as ctrl

# === 1. Definição da Planta ===
K_planta = 500
Gp = ctrl.TransferFunction([K_planta], [4, 1, 0])

# === 2. Definição dos Ganhos para Comparação ===
gains = {
    'Baixo (Lento)': 0.0001,
    'Projetado (10% Overshoot)': 0.00035, 
    'Alto (Rápido/Oscilatório)': 0.0008
}

t = np.linspace(0, 100, 1000)
meta = 100000 # R$ 100.000,00

plt.figure(figsize=(10, 6))

# === 3. Loop para Plotar cada Cenário ===
for label, Kc in gains.items():
    # Controlador C(s) = Kc
    C = ctrl.TransferFunction([Kc], [1])
    
    # Malha Fechada T(s) = (C*Gp) / (1 + C*Gp)
    T_sys = ctrl.feedback(C * Gp, 1)
    
    # Resposta ao Degrau
    t_resp, y_resp = ctrl.step_response(T_sys, T=t)
    
    # Plotagem (multiplicando y por 100.000 para virar Reais)
    plt.plot(t_resp, y_resp * meta, label=f'Kc = {Kc} ({label})')

# === 4. Detalhes do Gráfico ===
plt.axhline(meta, color='r', linestyle='--', label='Meta (R$ 100k)')
plt.title('Análise de Diferentes Ganhos Proporcionais (Letra E)')
plt.xlabel('Tempo (meses)')
plt.ylabel('Saldo Acumulado (R$)')
plt.legend()
plt.grid(True)
plt.show()