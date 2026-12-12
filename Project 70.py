#Students have to check the spread of values of different features using various Distribution charts.
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data = sns.load_dataset('penguins').dropna()

labels = ['bill_length_mm', 'flipper_length_mm', 'body_mass_g']

for l in labels:
    print("Box Plot - Distribution of", l)
    sns.boxplot(y=data[l], palette='winter')
    plt.title(f'Box Plot of {l}')
    plt.show()

for l in labels:
    print("Violin Plot - Distribution of", l)
    sns.violinplot(y=data[l], palette='winter')
    plt.title(f'Violin Plot of {l}')
    plt.show()

for l in labels:
    print("Density Plot - Distribution of", l)
    sns.kdeplot(x=data[l], fill=True, color='teal')
    plt.title(f'Density Plot of {l}')
    plt.show()

for l in labels:
    print("Histogram - Distribution of", l)
    plt.hist(x=data[l], bins=15, color='skyblue', edgecolor='black')
    plt.title(f'Histogram of {l}')
    plt.xlabel(l)
    plt.ylabel('Frequency')
    plt.show()

for l in labels:
    print("Dist Plot - Distribution of", l)
    sns.histplot(data[l], kde=True, color='purple')
    plt.title(f'Dist Plot of {l}')
    plt.xlabel(l)
    plt.show()
