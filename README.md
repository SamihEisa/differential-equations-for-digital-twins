# Differential equations for digital twins

A progressive computational introduction for computer science researchers. All physiological models are synthetic and must not be used for clinical decisions.

## Start

```sh
python -m venv .venv
# activate the environment (Windows: .venv\Scripts\activate)
python -m pip install -r requirements.txt
python -m pytest -q
jupyter lab
```

Open tutorials in numerical order. Each notebook contains a derivation, experiment, plot, exercise and solution. The executed outputs are retained. The final project integrates the concepts; see `docs/research_connections.md` for limitations and research questions.

## Curriculum
1. [Derivatives and integration](tutorials/01_derivatives_and_integration.ipynb)
2. [First-order ODEs](tutorials/02_first_order_odes.ipynb)
3. [Second-order ODEs](tutorials/03_second_order_odes.ipynb)
4. [Coupled ODEs](tutorials/04_coupled_odes.ipynb)
5. [Numerical methods](tutorials/05_numerical_methods.ipynb)
6. [State-space models](tutorials/06_state_space_models.ipynb)
7. [Stability and sensitivity](tutorials/07_stability_and_sensitivity.ipynb)
8. [Partial differential equations](tutorials/08_partial_differential_equations.ipynb)
9. [Stochastic differential equations](tutorials/09_stochastic_differential_equations.ipynb)
10. [Inverse problems](tutorials/10_parameter_estimation.ipynb)
11. [Data assimilation](tutorials/11_data_assimilation.ipynb)
12. [System identification and SINDy](tutorials/12_system_identification.ipynb)
13. [Physics-informed learning](tutorials/13_physics_informed_learning.ipynb)
14. [Multi-timescale Gait-Twin](tutorials/14_multiscale_dynamics.ipynb)
15. [Co-simulation and DTSOL](tutorials/15_cosimulation.ipynb)
16. [VVUQ and gated updates](tutorials/16_verification_and_validation.ipynb)

## Scope
The physics-informed lab uses a polynomial surrogate, SINDy uses a minimal NumPy implementation, and co-simulation uses local emulation. These are foundations for PINNs, PySINDy and HELICS, not implementations of those external packages.
