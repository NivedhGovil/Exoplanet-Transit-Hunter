import matplotlib.pyplot as plt
import csv
from pathlib import Path

test_path = Path(__file__).parent/ "data" / "exoTest.csv"
# fig,ax = plt.subplots(figsize=(10,5))


with test_path.open("r") as file: 
    for rank, line in enumerate(csv.reader(file)):
        if rank >= 2:
            break
        
        print(line)