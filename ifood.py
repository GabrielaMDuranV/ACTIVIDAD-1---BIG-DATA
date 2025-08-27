# Importar las librerías necesarias (install.packages y library)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Leer el archivo CSV (read.csv)
data = pd.read_csv("ifood_df.csv")

# Mostrar las primeras filas para verificar la carga
print("Primeras 5 filas del dataset:")
print(data.head())
print("\n" + "="*50 + "\n")

# Seleccionar una columna (dataIncome)
print("Columna Income:")
print(data['Income'].head())
print("\n" + "="*50 + "\n")

# Filtros de datos (filter)
print("Personas con Income >= 10000:")
filtered_data = data[data['Income'] >= 10000]
print(f"Número de registros filtrados: {len(filtered_data)}")
print(filtered_data.head())
print("\n" + "="*50 + "\n")

# Crear campos o variables (mutate)
data['adulto_mayor'] = data['Age'] >= 60
print("Dataset con nueva columna 'adulto_mayor':")
print(data[['Age', 'adulto_mayor']].head())
print("\n" + "="*50 + "\n")

# Estadísticas descriptivas (summary)
print("Estadísticas descriptivas:")
stats = data[['Income', 'Age', 'adulto_mayor']].describe()
print(stats)

# Para la variable booleana adulto_mayor, agregamos conteos
print("\nConteos de adulto_mayor:")
print(data['adulto_mayor'].value_counts())
print("\n" + "="*50 + "\n")

# Gráficos (ggplot + geom_boxplot)
print("Generando gráfico de cajas...")
plt.figure(figsize=(10, 6))
sns.boxplot(x='adulto_mayor', y='Income', data=data)
plt.title('Income por condición de adulto mayor')
plt.xlabel('Es adulto mayor (Age >= 60)')
plt.ylabel('Income')
plt.show()

# Información adicional del dataset
print("\nInformación del dataset:")
print(f"Dimensiones: {data.shape}")
print(f"Columnas: {list(data.columns)}")
print("\nTipos de datos:")
print(data.dtypes)