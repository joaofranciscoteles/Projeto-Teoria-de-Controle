import control as ct
import matplotlib.pyplot as plt
import numpy as np

# ==========================================
# 1. Definição do Sistema
# ==========================================
# Planta: 500 / (4s^2 + s)
K_planta = 500
Gp = ct.TransferFunction([K_planta], [4, 1, 0])

# ==========================================
# 2. Configuração do Teste
# ==========================================

Kc_fixo = 0.001 

# Lista de valores de Td para comparar
# Td = 0: É o controle P puro (para servir de base)
# Td = 2: Um valor intermediário
# Td = 5: Um valor alto (muito amortecimento)
valores_Td = [0, 2, 5]

# Tempo de simulação
t = np.linspace(0, 50, 1000)
meta = 100000

plt.figure(figsize=(10, 6))

# ==========================================
# 3. Loop de Simulação
# ==========================================
print(f"=== Comparação para Kc fixo = {Kc_fixo} ===")

for Td in valores_Td:
    # Cria o controlador PD: Kc * (1 + Td*s)
    # Numerador: [Kc*Td, Kc] -> Kc*Td*s + Kc
    # Denominador: [1]
    C_pd = ct.TransferFunction([Kc_fixo * Td, Kc_fixo], [1])
    
    # Malha Fechada
    sys_cl = ct.feedback(C_pd * Gp, 1)
    
    # Simulação
    t_resp, y_resp = ct.step_response(sys_cl, T=t)
    y_final = y_resp * meta
    
    # Cálculo de Métricas Rápidas
    info = ct.step_info(sys_cl)
    os = info['Overshoot']
    ts = info['SettlingTime']
    
    # Plotagem
    label_txt = (f'Td = {Td},Ts: {ts:.1f}m')
    plt.plot(t_resp, y_final, label=label_txt, linewidth=2)
    
    print(f"Td={Td}: Sobressinal={os:.2f}%, Acomodação={ts:.2f} meses")

# ==========================================
# 4. Ajustes do Gráfico
# ==========================================
plt.axhline(meta, color='r', linestyle='--', label='Meta (100k)')
plt.title(f'Efeito da Ação Derivativa (Td) na Resposta Temporal (Kc={Kc_fixo})')
plt.xlabel('Tempo (meses)')
plt.ylabel('Saldo (R$)')
plt.grid(True)
plt.legend()
plt.show()