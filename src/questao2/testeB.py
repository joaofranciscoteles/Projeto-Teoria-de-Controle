import numpy as np
import matplotlib.pyplot as plt
import control as ctrl

# ===============================
# Parâmetros do sistema
# ===============================

K = 500        # ganho da planta
tau = 4        # constante de tempo (meses)
Kc = 0.0006357 # ganho proporcional estimado

# ===============================
# Planta Gp(s) = 500 / [s(4s+1)]
# ===============================

Gp = ctrl.TransferFunction([K], [4, 1, 0])

# ===============================
# Controlador proporcional
# ===============================

C = ctrl.TransferFunction([Kc], [1])

# ===============================
# Malha fechada (realimentação unitária)
# ===============================

T = ctrl.feedback(C * Gp, 1)

# ===============================
# Resposta ao degrau
# ===============================

t = np.linspace(0, 200, 1000)  # tempo em meses
t, y = ctrl.step_response(T, t)

# ===============================
# Plot da resposta
# ===============================

plt.figure()
plt.plot(t, y)
plt.xlabel("Tempo (meses)")
plt.ylabel("Resposta ao degrau")
plt.title("Resposta ao Degrau – Controle Proporcional (P)")
plt.grid(True)
plt.show()

# ===============================
# Métricas automáticas
# ===============================

info = ctrl.step_info(T, T=t)

print("=== Métricas da resposta ===")
print(f"Sobressinal: {info['Overshoot']:.2f}%")
print(f"Tempo de acomodação (2%): {info['SettlingTime']:.2f} meses")
print(f"Valor final: {info['SteadyStateValue']:.4f}")
