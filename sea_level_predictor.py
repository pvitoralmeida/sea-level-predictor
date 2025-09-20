import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter("Year", "CSIRO Adjusted Sea Level", data=df)

    # Create first line of best fit
    slope, interception, r_value, p_value, std_err = linregress(df['Year'], df["CSIRO Adjusted Sea Level"])

    years_all = pd.Series([i for i in range(1880, 2051)])
    line_all = years_all * slope + interception

    plt.plot(years_all, line_all, 'r', label='Linha de Melhor Ajuste (Todos os Dados)')

    # Create second line of best fit
    df2000 = df[df['Year'] >= 2000]

    slope2000, interception2000, r_value2000, p_value2000, std_err2000 = linregress(df2000['Year'], df2000["CSIRO Adjusted Sea Level"])

    years_2000 = pd.Series([i for i in range(2000, 2051)])
    line_2000 = years_2000 * slope2000 + interception2000

    plt.plot(years_2000, line_2000, 'b', label='Linha de Melhor Ajusta (Dados desde 2000)')

    # Add labels and title
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.grid(True)

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()