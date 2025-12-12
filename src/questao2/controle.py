import numpy as np
import matplotlib.pyplot as plt
import control as ctrl

K = 500
Kc = 6.16e-4

Gp = ctrl.TransferFunction([K], [4, 1, 0])
C = ctrl.TransferFunction([Kc], [1])

T = ctrl.feedback(C * Gp, 1)

t = np.linspace(0, 120, 4000)
t, y = ctrl.step_response(T, t)

plt.figure()
plt.plot(t, y * 100000)
plt.xlabel("Tempo (meses)")
plt.ylabel("Saldo (R$)")
plt.title("Resposta ao degrau – Sistema COM controle P")
plt.grid(True)
plt.show()

