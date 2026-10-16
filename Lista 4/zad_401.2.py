# lista 4 zad 1 2

import typer
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

def seir(y: list[int], t: float, beta: float, sigma: float, gamma: float):
    """Funkcja zwracająca układ równań różniczkowych w modelu SEIR"""
    S, E, I, R = y
    N = S + E + I + R
    ds_dt = -beta*S*I/N
    de_dt = beta*S*I/N - sigma*E
    di_dt = sigma*E - gamma*I
    dr_dt = gamma*I
    return ds_dt, de_dt, di_dt, dr_dt

app = typer.Typer()

@app.command()
def graph(
    S0: float = typer.Option(999, "-S0", "--Susceptible"),
    E0: float = typer.Option(1, "-E0", "--Exposed"),
    I0: float = typer.Option(0, "-I0", "--Infected"),
    R0: float = typer.Option(0, "-R0", "--Recovered"),
    beta: float = typer.Option(1.34, "-beta", "--beta_coefficient"),
    sigma: float = typer.Option(0.19, "-sigma", "--sigma_coefficient"),
    gamma: float = typer.Option(0.34, "-gamma", "--gamma_coefficient"),
):
    t = np.linspace(0,100)
    y0 = [S0, E0, I0, R0]
    sol = odeint(seir, y0, t, args=(beta,sigma,gamma))
    plt.plot(t, sol[:,0], label="Susceptible (S)")
    plt.plot(t, sol[:,1], label="Exposed (E)")
    plt.plot(t, sol[:,2], label="Infected (I)")
    plt.plot(t, sol[:,3], label="Recovered (R)")
    plt.legend(loc="best")
    plt.xlabel("Time in days")
    plt.ylabel("Number of ___ per 1000 people")
    plt.grid()
    plt.show()


if __name__ == "__main__":
    app()