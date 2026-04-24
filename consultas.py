import pandas as pd
import matplotlib.pyplot as plt

#Pa convertir datos a numero (el tiempo) y limpiar los -
def cargar_datos(path="datos.csv"):
    df = pd.read_csv(path)
    def a_segundos(tiempo_str):
        try:
            m, s = tiempo_str.replace('m', '').replace('s', '').split()
            return int(m) * 60 + int(s)
        except: return 0

    df['Segundos'] = df['Game Length'].apply(a_segundos)
    df['Task Completed'] = pd.to_numeric(df['Task Completed'], errors='coerce').fillna(0)
    df['Imposter Kills'] = pd.to_numeric(df['Imposter Kills'], errors='coerce').fillna(0)
    df['Region'] = df['Region/Game Code'].str.split('/').str[0].str.strip()
    return df

#Consultas
def grafica_probabilidad_victoria_tiempo(df):
    df['Rango_Minutos'] = (df['Segundos'] // 300) * 5 
    data = df.groupby('Rango_Minutos')['Outcome'].apply(lambda x: (x == 'Win').mean() * 100)
    plt.figure(figsize=(7, 5))
    data.plot(kind='line', marker='s', color='teal')
    plt.title("Probabilidad de Victoria según Duración (Periodos de 5 min)")
    plt.ylabel("% Victoria")
    plt.grid(True, linestyle=':')
    plt.show()

def grafica_asesinatos_tiempo(df):
    imp = df[df['Team'] == 'Imposter']
    plt.figure(figsize=(7, 5))
    plt.scatter(imp['Segundos']/60, imp['Imposter Kills'], alpha=0.6, color='red')
    plt.title("Letalidad: Kills vs Minutos de Juego")
    plt.xlabel("Minutos")
    plt.ylabel("Kills")
    plt.show()

def grafica_letalidad_region(df):
    data = df[df['Team'] == 'Imposter'].groupby('Region')['Imposter Kills'].mean()
    plt.figure(figsize=(7, 5))
    data.plot(kind='bar', color='#e74c3c')
    plt.title("Promedio de Kills del Impostor por Región")
    plt.xticks(rotation=0)
    plt.show()

def grafica_impacto_tareas_victoria(df):
    crew = df[df['Team'] == 'Crewmate'].copy()
    data = crew.groupby('Task Completed')['Outcome'].apply(lambda x: (x == 'Win').mean() * 100)
    plt.figure(figsize=(7, 5))
    data.plot(kind='bar', color='#3498db')
    plt.title("% de Victoria según Cantidad de Tareas Completadas")
    plt.xlabel("Número de Tareas")
    plt.ylabel("Tasa de Victoria (%)")
    plt.show()

def grafica_sabotajes_pie(df):
    data = df['Sabotages Fixed'].value_counts().sort_index()
    plt.figure(figsize=(8, 6))
    patches, texts, autotexts = plt.pie(data, autopct='%1.1f%%', startangle=140)
    plt.legend(patches, [f"{int(float(i))} Sabotajes" for i in data.index], title="Leyenda", loc="best")
    plt.title("Distribución de Sabotajes Arreglados")
    plt.show()

def grafica_eficiencia_tareas(df):
    df_crew = df[df['Team'] == 'Crewmate'].copy()
    df_crew['Eficiencia'] = df_crew['Task Completed'] / (df_crew['Segundos'] / 60)
    data = df_crew.groupby('Region')['Eficiencia'].mean()
    plt.figure(figsize=(7, 5))
    data.plot(kind='bar', color='#3498db')
    plt.title("Eficiencia (Tareas/Min) por Región")
    plt.show()

def grafica_outcome_pie(df):
    data = df['Outcome'].value_counts()
    plt.figure(figsize=(8, 6))
    patches, texts, autotexts = plt.pie(data, autopct='%1.1f%%', colors=['#2ecc71', '#e74c3c'])
    plt.legend(patches, data.index, title="Resultado", loc="best")
    plt.title("Porcentaje de Victorias vs Derrotas")
    plt.show()

def grafica_tareas_vs_resultado(df):
    data = pd.crosstab(df['All Tasks Completed'], df['Outcome'])

    data = data.rename(index={'-': 'Impostor (N/A)', 'No': 'Incompletas', 'Yes': 'Completadas'})

    fig, ax = plt.subplots(figsize=(7, 5))
    data.plot(kind='bar', color=['#95a5a6', '#f1c40f'], ax=ax)
    ax.set_title("Resultado de Partida según Estado de Tareas")
    ax.set_xlabel("Estado de Tareas")
    ax.set_ylabel("Número de Partidas")
    ax.tick_params(axis='x', rotation=0)
    plt.show()

def grafica_muertes_minuto(df):
    muertos = df[df['Murdered'] == 'Yes'].copy()
    muertos['Minuto'] = muertos['Segundos'] // 60
    data = muertos['Minuto'].value_counts().sort_index()
    plt.figure(figsize=(7, 5))
    data.plot(kind='bar', color='orange')
    plt.title("Frecuencia de Muertes por Minuto transcurrido")
    plt.show()

def grafica_tareas_equipo(df):
    data = df.groupby('Team')['Task Completed'].mean()
    plt.figure(figsize=(7, 5))
    data.plot(kind='bar', color=['#34495e', '#e67e22'])
    plt.title("Carga de Tareas Promedio por Equipo")
    plt.xticks(rotation=0)
    plt.show()