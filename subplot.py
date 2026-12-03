import seaborn as sns
import matplotlib.pyplot as plt

mpg=sns.load_dataset('mpg')

plt.figure(figsize=(10,10)) 

plt.subplot(2,2,1)
sns.scatterplot(y='acceleration',x='horsepower',hue='origin',data=mpg)

plt.subplot(2,2,2)
sns.scatterplot(y='acceleration',x='horsepower',hue='origin',data=mpg)


plt.subplot(2,2,3)
sns.boxplot(y='acceleration',x='origin',data=mpg)

plt.show()