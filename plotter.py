import matplotlib.pyplot as plt

class Plotter:
    def __init__(self, f, rcs):
        self.f = f
        self.rcs = rcs
    def plot(self):
        plt.plot(self.f, self.rcs)
        plt.xlabel("Частота, Гц")
        plt.ylabel("ЭПР, м^2")
        plt.title("Зависимость ЭПР сферы от частоты")
        plt.grid()
        plt.show()