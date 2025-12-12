import control as ctrl
import matplotlib.pyplot as plt

# =========================
# Planta: Gp(s) = 500 / [s(4s+1)]
# =========================
K = 500
Gp = ctrl.TransferFunction([K], [4, 1, 0])

# =========================
# Lugar Geométrico das Raízes
# =========================
plt.figure()
ctrl.root_locus(Gp, grid=True)
plt.title("Lugar Geométrico das Raízes – Controle Proporcional")
plt.xlabel("Parte Real")
plt.ylabel("Parte Imaginária")
plt.show()
