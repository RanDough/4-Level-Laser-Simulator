# 4-Level Laser Properties Simulator

This was a fully interactive simulation I made for my Laser Physics class. I must say that this simulation makes learning about how the different parameters of a 4-level laser change different aspects and properties of the output intensity and populations.

I made the simulation as intuitive as possible and even made some user friendly updates for future students learning about 4 level laser. You can see how a 4-Level Laser properties change when there's nothing but pumping and decay, when there's only stimulated emission and when there is a cavity.

---

## Features

### Interactive Controls & UI
* **Simulation Modes:**
  * **Stimulated Emission:** Simulates full laser rate equations coupled to optical intensity $I(t)$ over `10 µs`, with independent toggles for **With Cavity Loss** and **With Spontaneous Emission**.
  * **Without Stimulated Emission:** Isolates pure optical pumping and non-radiative/radiative relaxation dynamics (`N1`–`N4`) over `10 µs` (including thermal back-population $\gamma_{12}$ at $T = 300\text{ K}$).
* **Plot Views:** Switch dynamically between **Population** (with individual toggles for `N₁`, `N₂`, `N₃`, `N₄`), **Intensity** ($\text{W/m}^2$), **Ratio** ($N_3 / N_2$), and **Inversion** ($N_3 - N_2$).
* **Automatic Steady-State Readout:** Detects when intensity, population ratio, or inversion reaches equilibrium and displays the steady-state value directly in the plot title.
* **Precision Input & Zoom:** Adjust parameters smoothly via sliders or enter exact values into the companion text boxes. Use the **Zoom** slider (or Matplotlib's toolbar zoom box) to inspect nanosecond-scale transient spikes and relaxation ripples.
<p align="center"><img width="1000" alt="Screenshot 2026-12-04 at 11 45 22 PM" src="https://github.com/user-attachments/assets/4f717137-34f4-487d-91d9-3100c0e8b932" /></p>

### Adjustable Atomic Parameters
* **Pumping Rate (`P`):** $0.1\text{–}1000 \times 10^7\text{ s}^{-1}$
* **Upper Pump-to-Metastable Decay (`γ₄₃`):** $0.1\text{–}1000 \times 10^7\text{ s}^{-1}$
* **Upper Laser Level Decay (`γ₃₂`):** $0.1\text{–}1000 \times 10^4\text{ s}^{-1}$
* **Lower Laser Level Drain (`γ₂₁`):** $0.1\text{–}1000 \times 10^7\text{ s}^{-1}$
* **Total Active Atom Density (`N_total`):** $0.01\text{–}10000 \times 10^{20}\text{ atoms/m}^3$


### Interactive Optical Cavity Controls
When **With Cavity Loss** is enabled under **Stimulated Emission**, four cavity sliders appear to control photon lifetime and lasing threshold:
* **Mirror Reflectivities (`R1`, `R2`):** $0.00\text{–}1.00$ (default `0.99`)
* **Cavity Length (`L`):** $0.00\text{–}3.00\text{ m}$ (default `0.10 m`)
* **Refractive Index (`n`):** $0.00\text{–}3.00$ (default `1.52`)

### Interesting Laser Properties to Test Out
**Giant Pulse (Gain Switching)**
<br>Builds up slowly, fires one massive isolated spike and drops back down because stimulated emission drains $N_3$ faster than the slow pump can refill it.
<p align="center"><img height="150" alt="Screenshot 2026-12-04 at 10 44 36 PM" src="https://github.com/user-attachments/assets/87155abf-374b-4f6d-b092-fd0625a80614" /><img height="150" alt="Screenshot 2026-12-04 at 10 44 14 PM" src="https://github.com/user-attachments/assets/fac7791a-edf8-4bc2-9c3c-f69e419a7528" /></p>

**Mirrorless Amplified Emission (Optical Bleaching)**
<br>When there is no Cavity losses, **Intensity** grows into a linear ramp while **Ratio** clamps right onto `1.0` and  $N_3$ and $N_2$ equalise.
<p align="center"><img width="600" alt="Mirrorless Amplified Emission" src="https://github.com/user-attachments/assets/b7301be7-810b-482c-9fdc-fd9551949bd5" /></p>

**Atomic Cascade** 
<br>See exactly how the population of each state decays and excites.
<p align="center"><img width="600" alt="Screenshot 2026-12-04 at 10 33 00 PM" src="https://github.com/user-attachments/assets/4c616769-ee77-4499-9a53-83fbf6733df4" /></p>

**Self-Terminating Laser (Lower-Level Bottleneck)**
<br>Fires a tiny startup flash while $N_2$ is still empty ($N_3/N_2<1$), then chokes off permanently (like a Nitrogen or Copper-Vapor laser)
<p align="center"><img height="150" alt="Screenshot 2026-12-04 at 10 42 51 PM" src="https://github.com/user-attachments/assets/8ede29e8-b03b-4c92-9e8d-35ec707df120" />
<img height="150" alt="Screenshot 2026-12-04 at 10 43 11 PM" src="https://github.com/user-attachments/assets/11776104-60df-44b5-9581-d19e54e78767" />
</p>

*and many more....*

## Physical Model (Coupled Rate Equations)

The simulator solves the coupled differential equations governing population densities $N_1, N_2, N_3, N_4$ ($\text{m}^{-3}$) and intracavity optical intensity $I$ ($\text{W/m}^2$):

$$\begin{aligned}
\frac{dN_1}{dt} &= -P N_1 + \gamma_{21} N_2 - \gamma_{12} N_1 \\
\frac{dN_4}{dt} &= P N_1 - \gamma_{43} N_4 \\
\frac{dN_3}{dt} &= \gamma_{43} N_4 - \gamma_{32} N_3 - B_{32}(N_3 - N_2)\frac{I}{c} - A_{32} N_3 \\
\frac{dN_2}{dt} &= \gamma_{32} N_3 + B_{32}(N_3 - N_2)\frac{I}{c} + A_{32} N_3 - \gamma_{21} N_2 \\
\frac{dI}{dt} &= \left[ c\sigma (N_3 - N_2) - \alpha \right] I + \beta_{\text{sp}} A_{32} N_3 h\nu c
\end{aligned}$$

where the cavity decay rate $\alpha$ and threshold population inversion $\Delta N_{\text{th}}$ are given by:

$$\alpha = \frac{c(1 - R_1 R_2)}{2nL}, \qquad \Delta N_{\text{th}} = \frac{\alpha}{c\sigma}$$

### Numerical Implementation
- **ODE Integration:** Uses `scipy.integrate.solve_ivp` with adaptive time-stepping and non-linear cubic time-grid sampling ($t \propto u^3$) to resolve nanosecond-scale ignition spikes alongside microsecond steady-state equilibria.
- **Physical Scaling & Stability:** Derives Einstein $A_{32}$ and $B_{32}$ coefficients from the stimulated emission cross-section $\sigma$, transition linewidth $\Delta\nu$, and host refractive index $n$, while clamping numerical undershoot ($I \ge 0$) near zero.

---

## Installation
```bash
git clone https://github.com/RanDough/4-Level-Laser-Simulator.git
cd 4-Level-Laser-Simulator
pip install -r requirements.txt
```
## Usage
```python
python 4-lvl_laser.py
```
## Requirements
- matplotlib
- numpy
- scipy

## License
MIT License - see [LICENSE](LICENSE) file for details



