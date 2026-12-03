import seaborn as sns
import matplotlib.pyplot as plt

iris=sns.load_dataset('iris')

i1=iris.iloc[:10,0:4]


sns.heatmap(i1,cmap='coolwarm',annot=True)

plt.show()