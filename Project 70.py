#Students have to check the spread of values of different features using various Distribution charts.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

df = pd.read_csv('FuelConsumption.csv')

print("--- Null Values Check ---")
print(df.isnull().sum())

print("\n--- Dataset Info ---")
df.info()

print("\n--- Summary Statistics ---")
print(df.describe())

quant_cols = [
    'ENGINESIZE', 'CYLINDERS', 'FUELCONSUMPTION_CITY',
    'FUELCONSUMPTION_HWY', 'FUELCONSUMPTION_COMB',
    'FUELCONSUMPTION_COMB_MPG', 'CO2EMISSIONS'
]

plt.figure(figsize=(15, 12))
for i, col in enumerate(quant_cols, 1):
    plt.subplot(4, 2, i)
    sns.boxplot(x=df[col], color='skyblue')
    plt.title(f'Boxplot of {col}')
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))
sns.boxplot(data=df, x='FUELTYPE', y='CO2EMISSIONS', palette='Set2')
plt.title('CO2 Emissions Distribution by Fuel Type (Boxplot)')
plt.xlabel('Fuel Type (X=Regular, Z=Premium, D=Diesel, E=Ethanol E85)')
plt.ylabel('CO2 Emissions (g/km)')
plt.show()

plt.figure(figsize=(14, 6))
sns.boxplot(data=df, x='VEHICLECLASS', y='CO2EMISSIONS', palette='Set3')
plt.title('CO2 Emissions Distribution by Vehicle Class (Boxplot)')
plt.xlabel('Vehicle Class')
plt.ylabel('CO2 Emissions (g/km)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))
sns.violinplot(data=df, x='FUELTYPE', y='CO2EMISSIONS', palette='Set2')
plt.title('CO2 Emissions Distribution by Fuel Type (Violin Plot)')
plt.xlabel('Fuel Type')
plt.ylabel('CO2 Emissions (g/km)')
plt.show()

plt.figure(figsize=(14, 6))
sns.violinplot(data=df, x='VEHICLECLASS', y='CO2EMISSIONS', palette='Set3')
plt.title('CO2 Emissions Distribution by Vehicle Class (Violin Plot)')
plt.xlabel('Vehicle Class')
plt.ylabel('CO2 Emissions (g/km)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

plt.figure(figsize=(15, 12))
for i, col in enumerate(quant_cols, 1):
    plt.subplot(4, 2, i)
    sns.kdeplot(data=df, x=col, fill=True, color='teal')
    plt.title(f'Density Plot of {col}')
plt.tight_layout()
plt.show()

df[quant_cols].hist(bins=25, figsize=(15, 12), color='coral', edgecolor='black')
plt.suptitle('Histograms of All Quantitative Features', fontsize=16)
plt.tight_layout()
plt.show()

print("\n--- Skewness Values ---")
print(df[quant_cols].skew())

plt.figure(figsize=(15, 12))
for i, col in enumerate(quant_cols, 1):
    plt.subplot(4, 2, i)
    sns.histplot(data=df, x=col, kde=True, color='purple', bins=25)
    skew_val = df[col].skew()
    plt.title(f'Distribution of {col} (Skewness: {skew_val:.2f})')
plt.tight_layout()
plt.show()
