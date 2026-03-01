import matplotlib.pyplot as plt
import numpy as np

all_data = []
for n in range(100):
    all_data.append([])
for n in range(1,100):
    with open(f"./proportional/reports/report_{n}.csv", "r") as file:
        data = file.read().splitlines()
        data = data[1:]
        data = [line.split(",") for line in data]
        data = [float(line[3]) for line in data]
    for i in range(len(data)):
        all_data[i].append(data[i])
index = [i+1 for i in range(99)]

for n in range(100):
    data = all_data[n]
    plt.rcParams['font.family'] = 'serif'
    plt.rcParams['mathtext.fontset'] = 'cm'

    ax = plt.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_linewidth(2.0)
    ax.spines['bottom'].set_linewidth(2.0)
    ax.spines['left'].set_position(('outward', 4))
    ax.spines['bottom'].set_position(('outward', 4))


    plt.plot(index, data, 'o', color='#1f77b4', markersize=2, clip_on=False)
    plt.xlabel("Quota")
    plt.ylabel("Probability")
    plt.xlim(0, 101)
    plt.ylim(0, 1)
    plt.savefig(
        f"point={n + 1}.pdf", 
        dpi=300,              
        bbox_inches='tight',  
        transparent=False     
    )
    plt.close()