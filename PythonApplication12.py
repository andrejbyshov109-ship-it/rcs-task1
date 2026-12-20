from reader import Reader
from calculator import Calculator
from writer import Writer
from plotter import Plotter
a = Reader("task_rcs_01.json")
D, fmin,fmax = a.read(4)
b = Calculator(D, fmin,fmax)
f, lam, rcs =b.calculate()
c = Writer("results.json")
c.write(f, lam, rcs)
d = Plotter(f, rcs)
d.plot()






