import json

class Writer:
    def __init__(self,file):
        self.file = file
    def write(self, f, lam, rcs):
        a = {"data": []}
        for i in range(len(f)):
            a["data"].append({"freq": f[i],"lambda": lam[i], "rcs": rcs[i]})
        json.dump(a, open(self.file, "w"), indent = 4)




