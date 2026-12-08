import numpy as np

class SeismicGenerator:

    def __init__(self, Nt:int, Nx:int, dt:float, dx:float):
        self.Nt = Nt
        self.Nx = Nx
        self.dt = dt
        self.dx = dx
        self.t = np.arange(Nt) * self.dt
        self.x = np.linspace(-Nx/2, Nx/2, Nx + 1) * self.dx

    def generate_r_tx(self, p1: float, t01: float, A1: float, p2: float, t02: float, A2: float):
        r_tx = np.zeros((self.Nt, self.Nx))
        for i in range(self.Nx):
            t_1 = np.sqrt(t01**2 + (p1 * self.x[i])**2)
            t_2 = np.sqrt(t02**2 + (p2 * self.x[i])**2)


            idx1 = int(np.round(t_1/self.dt)) #временной отчет соответсвующий приходу волны в приемник i
            idx2 = int(np.round(t_2/self.dt))

            if 0 <= idx1 < self.Nt:
                r_tx[idx1, i] += A1
            if 0 <= idx2 < self.Nt:
                r_tx[idx2, i] += A2

        return r_tx

    def ricker(self, t0, freq, amp=1):

        t_ax = self.t
        a = (np.pi * freq * (t_ax - t0)) ** 2
        signal = amp * (1 - 2 * a) * np.exp(-a)
        return np.array(signal)

    def apply_wavelet(self, r_tx, signal):

        u0_tx = np.zeros_like(r_tx)
        for i in range(self.Nx):
            u0_tx[:, i] = np.convolve(r_tx[:, i], signal, mode='same')

        return u0_tx

    @staticmethod
    def add_noise(u0_tx, noise_level):
        noise = np.random.normal(0, noise_level, u0_tx.shape)
        return u0_tx + noise