# Colloidal Work Simulation

Simulation and analysis of the work distribution of a colloidal particle in an optical tweezer with time‑dependent stiffness.

This repository contains the code developed for the M.Sc. thesis:

“Work Distribution of a Colloidal Particle in an Optical Tweezer”

Amirhossein Lotfi

Sharif University of Technology – Department of Physics

September 2024

Supervisor: Dr. Shahin Rouhani

---

## Overview

This project simulates the stochastic dynamics of a colloidal particle trapped in an optical tweezer.

The optical trap is modeled as a harmonic potential whose spring constant changes with time.

When the trap stiffness is varied by an external protocol, work is performed on the particle.

Because the system is coupled to a thermal bath, the dynamics are stochastic and the work becomes a random variable.

The goal of this project is to:

- simulate forward and reverse thermodynamic protocols
- compute work distributions
- verify Crooks’   fluctuation theorem
- visualize stochastic trajectories and thermodynamic quantities

The implementation is written in Python and organized in a modular way to separate simulation, validation, and visualization.

---
## Scientific Context
The project explores concepts from stochastic thermodynamics, including:

- work fluctuations in small systems
- nonequilibrium processes
- fluctuation theorems
- Crooks fluctuation theorem

In the near‑equilibrium regime, the work distribution approaches a Gaussian distribution, which can be compared with theoretical predictions.

The simulations demonstrate that trajectories with work smaller than the free energy difference $\Delta F$ may occur due to thermal fluctuations without violating the second law of thermodynamics.

---
## Repository Structure

```text
ColloidalWorkSim/
├── data_generator.py
├── validation_test.py
├── plot.py
├── run.py
├── requirements.txt
├── .gitignore
├── /docs/figures
└── README.md
```
### data_generator.py
Generates stochastic trajectories of the particle and computes the work performed during forward and reverse protocols.
### validation_test.py
Implements validation of Crooks’ fluctuation theorem using the simulated work distributions.
### plot.py
Provides plotting utilities for:
- work probability distributions
- sample stochastic trajectories
### run.py
Main entry point of the project.

Provides a simple terminal interface to:

- run a new simulation
- load an existing simulation file
- perform different analyses
---
## Installation
Install the required Python packages:

```text 
pip install -r requirements.txt
```
Dependencies:
```text 
numpy
matplotlib
scipy
tqdm
```
---
## Runing the Project
Start the main program:
```text 
python run.py
```
You will be prompted to either:
- run a new simulation, or
- load an existing .npz simulation file

After loading or generating data, you can choose one of the following analyses:
1. Crooks Validation
2. Work Distribution Plot
3. Plot Sample Trajectories
4. Exit
---
## Simulation Output
Simulation results are stored in NumPy compressed files (.npz). Typical stored data include:
- stochastic trajectories
- forward work values
- reverse work values
- time grid
- simulation parameters
---
## Figures
Here are some sample figures you will get running this Project!
### ![Work Distribution](/docs/figures/Distribution.pdf)

### ![Sample Trajectories](/docs/figures/Trajectory.pdf)

---
## Author
Amirhossein Lotfi

Sharif University of Technology

Department of Physics
