import numpy  as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


car_crashes=sns.load_dataset('car_crashes')
print(car_crashes.head())
#1.Extrcat total bill and tip as numpy arrays.

total_crashes_np=car_crashes["total"].to_numpy()


print("Numpy Array -total_crashesh:\n",total_crashes_np[:10])

alcohol=pd.Series(car_crashes["alcohol"],name="alcohol_crashesh")
print(alcohol)

