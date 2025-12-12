import numpy as np
import matplotlib.pyplot as plt
import control as ctrl

K = 500
Gp = ctrl.TransferFunction([K], [4, 1, 0])

t = np.linspace(0, 120, 4000)
t, y = ctrl.step_response(Gp, t)

plt.figure()
plt.plot(t, y * 100000)
plt.xlabel("Tempo (meses)")
plt.ylabel("Saldo (R$)")
plt.title("Resposta ao degrau – Sistema SEM controle")
plt.grid(True)
plt.show()
