import seaborn as sns
import matplotlib.pyplot as plt
mpg=sns.load_dataset('mpg')
sns.displot(data=mpg,x='cylinders',bins=5)
plt.xlabel('No. of cylinders....')
plt.show()

