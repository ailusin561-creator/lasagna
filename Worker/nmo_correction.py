import numpy as np

class NMO:
    def __init__(self, u :np.ndarray, dx, dt):

        self.u = np.asarray(u, dtype=float) # u - сейсмограмма ОСТ
        self.Nx = self.u.shape[1]
        self.Nt = self.u.shape[0]
        self.dx = dx # шаг по сетке
        self.dt = dt # шаг по времени
        self.t_curve = None
        self.x = np.linspace(-self.Nx / 2, self.Nx / 2, self.Nx + 1) * dx # ось координат

    def curve_reflection_draw(self, t_0, p): # t_0 - глубинность, p - медленность(обратная величина скорости 1/v)

        t_curve = np.zeros((self.Nx + 1), dtype=int) # будущий массив временных отсчетов

        for i in range(len(self.x)):
            t = np.sqrt(t_0 ** 2 + (p * self.x[i]) ** 2)
            t_curve[i] += int(np.round(t / self.dt))

        self.t_curve = t_curve

        return self.t_curve, min(t_curve)

    def NMO_moving(self):


        t_0_idx = min(self.t_curve)
        t0_curve = self.t_curve.copy()
        t_moving = np.zeros_like(self.t_curve)
        for i in range(len(self.x)):
            t_idx = self.t_curve[i]
            t0_curve[i] -= t_idx - t_0_idx
            t_moving[i] -= t_idx - t_0_idx

        #U_NMO = self.u.copy()
        U_NMO = np.zeros_like(self.u)
        for i in np.arange(self.Nx):
            for j in np.arange(self.Nt):
                U_NMO[j + t_moving[i], i] = self.u[j, i]

        return U_NMO