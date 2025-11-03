import random
from termcolor import colored
import pyperclip as ppc

class fraction:
    def __init__(self, top, bottom):
        self.top = top
        self.bottom = bottom
    def getStr(self):
        maxlen = max([len(str(self.top)), len(str(self.bottom))])
        return [str(self.top).center(maxlen+2, " "), "―"*(maxlen+2), str(self.bottom).center(maxlen+2, " ")]

def printExp(parts):
    for layer in range(3):
        resultStr = ""
        for part in parts:
            if isinstance(part, fraction):
                resultStr += part.getStr()[0]
            else:
                if layer == 1:
                    #middle
                    resultStr += f" {part} "
                else:
                    resultStr += f" {' '*len(part)} "
        print(resultStr)

numOfProbs = int(input(colored("number of problems\n-> ", "cyan")))
print()
overridedProbType = input(colored("choose the type of problems (1.少数 2.分数 3.百分率 4.割合)\nleave empty if random\n-> ", "cyan"))

#decimals, fracs, percentages, ratio

#pie chart, bar chart

digits = 2

resultstr = ""
for i in range(numOfProbs):
    probType = random.randint(0, 3)
    if overridedProbType != "":
        probType = int(overridedProbType)-1
    num = round(random.uniform(0.05, 2), digits)
    if probType == 0:
        #decimal
        resultstr += "\n"
        resultstr += f"{num}\n"
        resultstr += "\n"
    elif probType == 1:
        #fracs
        f = fraction(int(num*10**digits), 10**digits)
        for line in f.getStr():
            resultstr += f"{line}\n"
    elif probType == 2:
        #percentages
        percentage = round(num * 10, digits-1)
        if percentage % 1 == 0:
            percentage = int(percentage)
        resultstr += "\n"
        resultstr += f"{percentage} %\n"
        resultstr += "\n"
    elif probType == 3:
        #ratios
        ratio = int(round(num, 1)*10)
        resultstr += "\n"
        resultstr += f"{ratio}割\n"
        resultstr += "\n"
    resultstr += "\n"
print(resultstr)
if input("copy? y/n\n-> ") == "y":
    ppc.copy(resultstr)
    print("copied!")
