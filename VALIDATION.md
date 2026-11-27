# Numerical Validation of the Time-Dependent Schrödinger Equation Simulation

## 1. Overview

This document summarizes the numerical validation tests performed on the one-dimensional time-dependent Schrödinger equation simulation.

The simulation uses the Crank–Nicolson finite-difference method to propagate a Gaussian wave packet for a free particle.

The numerical implementation is evaluated using three criteria:

1. Conservation of total probability.
2. Conservation of energy.
3. Agreement with the analytical probability-density solution for a freely propagating Gaussian wave packet.

## 2. Numerical Method

The time-dependent Schrödinger equation is

\[
i\hbar\frac{\partial\psi(x,t)}{\partial t}
=
\left[-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2}+V(x)\right]\psi(x,t).
\]

For this simulation, the potential is zero:

\[
V(x)=0.
\]

The spatial second derivative is approximated using a finite-difference discretization. Time evolution is performed using the Crank–Nicolson method, an implicit and norm-preserving time-integration scheme for a time-independent Hermitian Hamiltonian.

The simulation uses dimensionless units with \(\hbar=m=1\).

## 3. Standard Simulation Parameters

| Parameter | Value |
|---|---:|
| Spatial domain | [-10, 10] |
| Number of spatial grid points | 801 |
| Initial wave-packet center | -4.0 |
| Initial Gaussian width | 0.7 |
| Initial wave number | 2.0 |
| Time step | 0.005 |
| Total simulation time | 2.0 |
| Potential | 0 (free particle) |

## 4. Probability Conservation

The total probability is calculated from

\[
P(t)=\int |\psi(x,t)|^2\,dx.
\]

The numerical simulation produces the following results:

| Time | Total probability |
|---:|---:|
| 0.0 | 1.00000000 |
| 0.5 | 1.00000000 |
| 1.0 | 1.00000000 |
| 1.5 | 1.00000000 |
| 2.0 | 1.00000000 |

The results demonstrate excellent numerical conservation of probability over the simulated time interval.

## 5. Energy Conservation

The expectation value of energy is calculated using

\[
\langle E\rangle =
\int\psi^*(x,t)\hat H\psi(x,t)\,dx.
\]

The numerical results are:

| Time | Energy |
|---:|---:|
| 0.0 | 2.25434629 |
| 0.5 | 2.25434629 |
| 1.0 | 2.25434629 |
| 1.5 | 2.25434629 |
| 2.0 | 2.25434629 |

Maximum energy variation:

\[
\Delta E_{\max}=1.6076\times10^{-13}.
\]

This confirms excellent conservation of the discretized Hamiltonian's energy expectation value.

## 6. Analytical Probability-Density Validation

The numerical probability density is compared with the analytical free-particle Gaussian probability density.

The analytical wave-packet center is

\[
x_c(t)=x_0+\frac{\hbar k_0}{m}t.
\]

Its time-dependent width is

\[
\sigma_t=\sigma
\sqrt{1+\left(\frac{\hbar t}{2m\sigma^2}\right)^2}.
\]

The analytical probability density is

\[
|\psi(x,t)|^2=
\frac{1}{\sqrt{2\pi}\sigma_t}
\exp\left[-\frac{(x-x_c(t))^2}{2\sigma_t^2}\right].
\]

The relative \(L^2\) error is calculated as

\[
\epsilon(t)=
\sqrt{
\frac{\int\left(|\psi_{\mathrm{num}}|^2-
|\psi_{\mathrm{analytical}}|^2\right)^2dx}
{\int|\psi_{\mathrm{analytical}}|^4dx}
}.
\]

The validation results are:

| Time | Relative L2 error |
|---:|---:|
| 0.0 | 1.4355 × 10⁻¹⁴ |
| 0.5 | 6.6950 × 10⁻⁴ |
| 1.0 | 1.0495 × 10⁻³ |
| 1.5 | 1.2320 × 10⁻³ |
| 2.0 | 1.3243 × 10⁻³ |

At the final simulation time, the relative error is approximately 0.1324%.

The numerical probability density therefore agrees closely with the analytical free-particle solution.

## 7. Grid and Time-Step Refinement

Additional numerical tests were performed to examine the effect of spatial-grid and time-step refinement.

### Spatial refinement

Increasing the spatial grid from 801 to 1601 points, while retaining a time step of 0.005, reduced the final-time relative L2 error from approximately 0.1324% to 0.04294%.

### Time-step refinement

With 1601 spatial points, reducing the time step from 0.005 to 0.0025 further reduced the final-time relative L2 error from approximately 0.04294% to 0.03308%.

These tests demonstrate improved agreement with the analytical probability density under spatial and temporal refinement.

## 8. Conclusion

The numerical implementation demonstrates:

- Excellent conservation of total probability.
- Excellent conservation of the discretized energy expectation value.
- Close agreement between numerical and analytical probability densities.
- Improved numerical accuracy under spatial-grid and time-step refinement.

The results support the reliability of the Crank–Nicolson implementation for simulating the free propagation of a one-dimensional Gaussian wave packet over the investigated time interval.

The validation is specific to the tested free-particle configuration and does not, by itself, establish accuracy for arbitrary potentials or boundary conditions.