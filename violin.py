import seaborn as sns
import matplotlib.pyplot as plt

iris=sns.load_dataset('iris')




sns.catplot(x='species',y='sepal_length',kind='violin',data=iris)

plt.show()