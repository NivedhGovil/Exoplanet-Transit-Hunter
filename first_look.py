import matplotlib.pyplot as plt
import csv
from pathlib import Path
import numpy as np
import random


test_path = Path(__file__).parent/ "data" / "exoTrain.csv"
outpath = Path(__file__).parent / "flux.png"



with test_path.open("r") as file: 


    reader = csv.reader(file)
    
    header = next(reader)


    rows = list(enumerate(reader, start = 1))

    stars = rows[:5] + random.sample(rows[5:],10)

    """

    flux = []
    for i in first_star[1:]:
        flux.append(float(i))

    times = list(range(1,len(flux)+1))

    print(flux[0:3])

"""
    plt.figure(figsize=(15,8), layout="constrained")
    n = 1
    for row_num, star in stars: 
        
        flux = []
        for i in star[1:]:
            flux.append(float(i))
        
        times = list(range(1,len(flux)+1))

        plt.subplot(3,5,n)
        plt.plot(times,flux)
        plt.ylabel("Flux", fontsize=8)
        plt.xlabel("Step number", fontsize=8)
        plt.title(f"Row {row_num}, Label {star[0]}")
        n += 1

    plt.tight_layout(pad=2.0, h_pad=2.5, w_pad=2.5)
    plt.savefig(outpath,dpi= 150)
    plt.show()




