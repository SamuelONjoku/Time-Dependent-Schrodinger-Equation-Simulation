# Time-Dependent-Schrodinger-Equation-Simulation
Numerical simulation of one-dimensional quantum wave packet evolution using the Crank–Nicolson method and Python.


# Numerical Solution of the Time-Dependent Schrödinger Equation

## Overview

This project implements a numerical solution of the one-dimensional time-dependent Schrödinger equation using the **Crank–Nicolson method** and finite-difference spatial discretization.

The simulation models the propagation and dispersion of a Gaussian wave packet representing a free quantum particle. It demonstrates numerical time evolution, probability conservation, energy conservation, and agreement with an analytical free-particle solution.

The project is developed as part of my computational research portfolio in theoretical chemistry and quantum dynamics.

## Physical Model

The time-dependent Schrödinger equation is

\[
i\hbar\frac{\partial\psi(x,t)}{\partial t}
=
\left[
-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2}
+V(x)
\right]\psi(x,t).
\]

For this simulation, a free particle is considered:

\[
V(x)=0.
\]

Dimensionless units are used:

\[
\hbar=m=1.
\]

The initial wavefunction is a normalized Gaussian wave packet:

\[
\psi(x,0)=
A\exp\left[-\frac{(x-x_0)^2}{4\sigma^2}\right]
\exp(ik_0x),
\]

where \(A\) is the normalization constant.

## Numerical Method

The spatial second derivative is approximated using finite differences, producing a discretized Hamiltonian matrix.

Time evolution is performed using the Crank–Nicolson scheme:

\[
\left(I+\frac{i\Delta t}{2\hbar}H\right)\psi^{n+1}
=
\left(I-\frac{i\Delta t}{2\hbar}H\right)\psi^n.
\]

The resulting linear system is solved at each time step using sparse matrix factorization.

The Crank–Nicolson method is particularly useful for quantum dynamics because it provides stable time propagation and preserves the norm for a time-independent Hermitian Hamiltonian, up to numerical precision.

## Simulation Parameters

| Parameter | Value |
|---|---:|
| Spatial domain | [-10, 10] |
| Spatial grid points | 801 |
| Initial wave-packet center | -4.0 |
| Gaussian width | 0.7 |
| Initial wave number | 2.0 |
| Time step | 0.005 |
| Total simulation time | 2.0 |
| Potential | Free particle, V(x) = 0 |

## Simulation Results

### Gaussian Wave-Packet Propagation

The following figure shows the evolution of the Gaussian wave packet at selected times.

![Gaussian wave-packet snapshots](figures/wavepacket_snapshots.png)

The wave packet propagates in the positive spatial direction while spreading over time due to dispersion.

### Probability-Density Evolution

The following figure illustrates the time evolution of the probability density.

![Probability density evolution](figures/probability_density_evolution.png)

The spreading of the probability distribution reflects the dispersive dynamics of a freely propagating quantum wave packet.

## Numerical Validation

The numerical implementation was evaluated using:

- **Probability conservation:** The integrated probability remains approximately 1.00000000 throughout the simulation.
- **Energy conservation:** The maximum energy variation is approximately \(1.61\times10^{-13}\).
- **Analytical comparison:** The final-time relative L2 error in probability density is approximately 0.1324%.
- **Grid refinement:** Increasing the spatial grid from 801 to 1601 points reduces the final-time relative L2 error.
- **Time-step refinement:** Reducing the time step from 0.005 to 0.0025 further improves agreement with the analytical probability density.

Detailed numerical results are available in [VALIDATION.md](VALIDATION.md).

## Project Structure

```text
Time-Dependent-Schrodinger-Equation-Simulation/
│
├── figures/
│   ├── probability_density_evolution.png
│   └── wavepacket_snapshots.png
│
├── src/
│   └── time_dependent_schrodinger.py
│
├── README.md
├── VALIDATION.md
└── requirements.txt
```

## Installation and Requirements

The project uses Python 3.12 and the following scientific computing libraries:

- NumPy
- SciPy
- Matplotlib

Install the dependencies using:

```bash
pip install -r requirements.txt
```

## Running the Simulation

Clone the repository:

```bash
git clone https://github.com/SamuelONjoku/Time-Dependent-Schrodinger-Equation-Simulation.git
```

Navigate into the project directory:

```bash
cd Time-Dependent-Schrodinger-Equation-Simulation
```

Run the simulation:

```bash
python src/time_dependent_schrodinger.py
```

The program performs the numerical time evolution, reports validation results, and generates simulation figures in the `figures/` directory.

## Research Relevance

This project provides a numerical foundation for studying quantum wave-packet dynamics and time-dependent quantum systems.

The numerical techniques explored here are relevant to further investigations involving:

- Quantum dynamics and wave-packet propagation.
- Time-dependent quantum systems.
- Numerical solutions of quantum mechanical equations.
- Quantum transport and dispersion.
- Computational approaches to nonequilibrium quantum phenomena.

## Author

**Samuel O. Njoku**

Independent Researcher in Theoretical Chemistry

Research Interests: Theoretical Chemistry, Quantum Dynamics, Open Quantum Systems, Time Crystals, and Quantum Computing.

GitHub: [SamuelONjoku](https://github.com/SamuelONjoku)

ORCID: [0000-0002-0149-6269](https://orcid.org/0000-0002-0149-6269)