
"""
Numerical solution of the 1D time-dependent Schrödinger equation.

Method: Crank–Nicolson
System: Free particle in one dimension
Units: hbar = m = 1
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.sparse import diags, identity
from scipy.sparse.linalg import factorized


# --------------------------------------------------
# 1. Physical and numerical parameters
# --------------------------------------------------

hbar = 1.0
mass = 1.0

x_min = -10.0
x_max = 10.0
nx = 801

dt = 0.005
t_max = 2.0

x = np.linspace(x_min, x_max, nx)
dx = x[1] - x[0]

n_steps = int(t_max / dt)
time = np.linspace(0.0, t_max, n_steps + 1)


# --------------------------------------------------
# 2. Initial Gaussian wave packet
# --------------------------------------------------

x0 = -4.0
sigma = 0.7
k0 = 2.0

psi = np.exp(-(x - x0)**2 / (4.0 * sigma**2))
psi = psi * np.exp(1j * k0 * x)

# Normalize the wavefunction
norm = np.sqrt(np.sum(np.abs(psi)**2) * dx)
psi = psi / norm


# --------------------------------------------------
# 3. Construct the Hamiltonian
# --------------------------------------------------

# Free particle: V(x) = 0
# H = -(hbar^2 / 2m) * d^2/dx^2

main_diagonal = (
    hbar**2 / (mass * dx**2)
) * np.ones(nx)

off_diagonal = (
    -hbar**2 / (2.0 * mass * dx**2)
) * np.ones(nx - 1)

H = diags(
    [off_diagonal, main_diagonal, off_diagonal],
    offsets=[-1, 0, 1],
    format="csc"
)

# Identity matrix
I = identity(nx, format="csc")


# --------------------------------------------------
# 4. Crank–Nicolson matrices
# --------------------------------------------------

A = I + 0.5j * dt / hbar * H
B = I - 0.5j * dt / hbar * H

# Factorize A once for efficient repeated solutions
solve_A = factorized(A)


# --------------------------------------------------
# 5. Time evolution
# --------------------------------------------------

snapshot_times = [0.0, 0.5, 1.0, 1.5, 2.0]
snapshot_steps = {
    int(round(t / dt)): t for t in snapshot_times
}

snapshots = {}
density_history = []

# Store the initial probability density
density_history.append(np.abs(psi)**2)
snapshots[0.0] = psi.copy()

for step in range(1, n_steps + 1):

    # Crank–Nicolson time step
    rhs = B @ psi
    psi = solve_A(rhs)

    # Store probability density at every time step
    density_history.append(np.abs(psi)**2)

    # Save selected wavefunctions
    if step in snapshot_steps:
        t = snapshot_steps[step]
        snapshots[t] = psi.copy()


# --------------------------------------------------
# 6A. Check probability conservation
# --------------------------------------------------

print("Time-Dependent Schrödinger Equation")
print("----------------------------------")
print(f"Spatial grid points: {nx}")
print(f"Time step: {dt}")
print(f"Total simulation time: {t_max}")
print()

print("Probability normalization:")
for t, wavefunction in snapshots.items():
    probability = np.sum(
        np.abs(wavefunction)**2
    ) * dx

    print(f"t = {t:4.1f}: Integral = {probability:.8f}")


# --------------------------------------------------
# 6B. Check energy conservation
# --------------------------------------------------

print()
print("Energy conservation:")
energies = []

for t, wavefunction in snapshots.items():

    energy = np.real(
        np.vdot(wavefunction, H @ wavefunction) * dx
    )

    energies.append(energy)

    print(f"t = {t:4.1f}: Energy = {energy:.8f}")

energy_drift = max(energies) - min(energies)

print(f"Maximum energy variation = {energy_drift:.10e}")



# --------------------------------------------------
# 6C. Analytical validation of probability density
# --------------------------------------------------

print()
print("Analytical validation:")

for t, wavefunction in snapshots.items():

    # Analytical spreading width
    sigma_t = sigma * np.sqrt(
        1.0 + (hbar * t / (2.0 * mass * sigma**2))**2
    )

    # Analytical wave packet center
    center_t = x0 + hbar * k0 * t / mass

    # Analytical probability density
    analytical_density = (
        1.0 / (np.sqrt(2.0 * np.pi) * sigma_t)
    ) * np.exp(
        -(x - center_t)**2 / (2.0 * sigma_t**2)
    )

    # Numerical probability density
    numerical_density = np.abs(wavefunction)**2

    # Relative L2 error
    numerator = np.sum(
        (numerical_density - analytical_density)**2
    ) * dx

    denominator = np.sum(
        analytical_density**2
    ) * dx

    relative_error = np.sqrt(numerator / denominator)

    print(
        f"t = {t:4.1f}: "
        f"Relative L2 error = {relative_error:.8e}"
    )



# --------------------------------------------------
# 7. Plot wave packet snapshots
# --------------------------------------------------

plt.figure(figsize=(10, 6))

for t, wavefunction in snapshots.items():
    probability_density = np.abs(wavefunction)**2

    plt.plot(
        x,
        probability_density,
        label=f"t = {t:.1f}"
    )

plt.xlabel("Position x")
plt.ylabel(r"Probability density $|\psi(x,t)|^2$")
plt.title("Free Gaussian Wave Packet: Time Evolution")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "figures/wavepacket_snapshots.png",
    dpi=300
)

plt.close()


# --------------------------------------------------
# 8. Plot probability density as a space-time map
# --------------------------------------------------

density_history = np.array(density_history)

plt.figure(figsize=(10, 6))

plt.pcolormesh(
    x,
    time,
    density_history,
    shading="auto"
)

plt.xlabel("Position x")
plt.ylabel("Time t")
plt.title("Probability Density Evolution")
plt.colorbar(
    label=r"$|\psi(x,t)|^2$"
)

plt.tight_layout()

plt.savefig(
    "figures/probability_density_evolution.png",
    dpi=300
)

plt.close()

print()
print("Simulation completed successfully.")
print("Figures saved in the figures/ directory.")
