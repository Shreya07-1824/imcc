#import liabraries
import numpy  as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


#load tip dataset

tips=sns.load_dataset('tips')
#1.Extrcat total bill and tip as numpy arrays.

total_bill_np=tips["total_bill"].to_numpy()
tip_np=tips['tip'].to_numpy()

print("Numpy Array -total_bill:\n",total_bill_np[:10])
print("Numpy array- tip:\n",tip_np[:10])

#2.detect missing values in tip and total bill(5m)
missing_total_bill=tips['total_bill'].isna().sum()
missing_tip=tips['tip'].isna().sum()

print("\n missing total_bill values:",missing_total_bill)
print("missing tip valus",missing_tip)


#3.fill missing tip with the median(5m)
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)

print("\n median tip:",median_tip)
print("missing tip values after filling:",tips['tip'].isna().sum())

#4.rank customers by tip percentage(5m)
tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)

print("\ntop 5 ranked customers by tip percentage")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

#5.scatter plot:total bill vs tip(8M)
plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')
plt.title('Scatter plot:Total Bill vs Tip')
plt.grid(True)
plt.show()