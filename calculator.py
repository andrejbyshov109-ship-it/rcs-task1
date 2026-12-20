import numpy as np
from scipy.special import spherical_jn, spherical_yn
c = 299792458

class Calculator:
    def __init__(self, D, fmin, fmax):
        self.D = D
        self.fmin = fmin
        self.fmax = fmax
    def calculate(self):
        r = self.D/2
        step = (self.fmax-self.fmin)/100
        count_f = []
        for i in range(100):
            f = (self.fmin + i * step)
            count_f.append(f)
        lambdas = []
        rcs = []
        for f in count_f:
            lam = c/f
            lambdas.append(lam)
            k = 2 * np.pi/lam
            kr = k * r
            sum_jn = []
            sum_yn = []
            sum_h = []
            for n in range(35):
                jn = (spherical_jn(n,kr))
                sum_jn.append(jn)
                yn = (spherical_yn(n,kr))
                sum_yn.append(yn)
                hn = (sum_jn[n]+1j*sum_yn[n])
                sum_h.append(hn)
            sum_a = []
            sum_b = []
            summ = 0
            for n in range(1, 35):
                an = sum_jn[n]/sum_h[n]
                sum_a.append(an)
                bn = (kr*sum_jn[n-1]-n*sum_jn[n])/(kr*sum_h[n-1]-n*sum_h[n])
                sum_b.append(bn)   
                a = ((-1)** n)*(n+0.5)*(sum_b[n-1]-sum_a[n-1])
                summ += a
            sigma = (lam**2/np.pi)*(abs(summ))**2
            rcs.append(sigma)
        return count_f, lambdas, rcs






