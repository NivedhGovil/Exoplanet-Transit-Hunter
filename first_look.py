import matplotlib.pyplot as plt
import csv
from pathlib import Path
import numpy as np



test_path = Path(__file__).parent/ "data" / "exoTest.csv"

plt.plot(figsize=(8, 4))



with test_path.open("r") as file: 
    reader = csv.reader(file)
    
    header = next(reader)

    first_star = next(reader)


    flux = []
    for i in first_star[1:]:
        flux.append(float(i))

    times = list(range(1,len(flux)+1))

    print(flux[0:3])
    
    plt.plot(times,flux)
    plt.ylabel("Flux", fontsize=15)
    plt.xlabel("Step number", fontsize=15)
    plt.title(f" Row: 1 Label:{first_star[0]}")
    plt.show()




