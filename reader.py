import json


class Reader:
    def __init__(self, file):
        self.file = file

    def read(self, var):
        a = json.load(open(self.file))
        for i in range(len(a["data"])):
            if a["data"][i]["variant"]["number"] == var:
                D = float(a["data"][i]["variant"]["D"])
                fmin = float(a["data"][i]["variant"]["fmin"])
                fmax = float(a["data"][i]["variant"]["fmax"])
                return D, fmin, fmax