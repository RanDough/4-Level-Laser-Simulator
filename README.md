# 4 Level Laser Properties Simulator

This was a fully interactive simulation I made for my Laser Physics class. I must say that this simulation makes learning about how the different parameters of a 4 level laser change different aspects and properties of the output intensity and populations.

I made the simulation as intuitive as possible and even made some user friendly updates for future students learning about 4 level laser. You can see how a 4 Level Laser properties change when there's nothing but pumping and decay, when there's only stimulated emission and when there is a cavity.

---

## Features

### Interactive Controls & UI
* **Simulation Modes:**
  * **Stimulated Emission:** Simulates full laser rate equations coupled to optical intensity I(t) over `10 µs`, with independent toggles for **With Cavity Loss** and **With Spontaneous Emission**.
  * **Without Stimulated Emission:** Isolates pure optical pumping and non-radiative/radiative relaxation dynamics (`N1`–`N4`) over `10 µs` (including thermal back-population.
* **Plot Views:** Switch dynamically between **Population** (with individual toggles for `N₁`, `N₂`, `N₃`, `N₄`), **Intensity**, **Ratio** , and **Inversion**.
* **Automatic Steady-State Readout:** Detects when intensity, population ratio, or inversion reaches equilibrium and displays the steady-state value directly in the plot title.
* **Precision Input & Zoom:** Adjust parameters smoothly via sliders or enter exact values into the companion text boxes. Use the **Zoom** slider (or Matplotlib's toolbar zoom box) to inspect nanosecond-scale transient spikes and relaxation ripples.

### Adjustable Atomic Parameters
* **Pumping Rate (`P`)** 
* **Upper Pump-to-Metastable Decay (`γ₄₃`)**
* **Upper Laser Level Decay (`γ₃₂`)**
* **Lower Laser Level Drain (`γ₂₁`)**
* **Total Active Atom Density (`N_total`)**

### Interactive Optical Cavity Controls
When **With Cavity Loss** is enabled under **Stimulated Emission**, four cavity sliders appear to control photon lifetime and lasing threshold:
* **Mirror Reflectivities (`R1`, `R2`)**
* **Cavity Length (`L`)** 
* **Refractive Index (`n`)** 
---

## Installation
```bash
git clone https://github.com/RanDough/4-Level-Laser-Simulator.git
cd 4-Level-Laser-Simulator
pip install -r requirements.txt
```
##Usage
```python
python 4-lvl_laser.py
```
## Requirements
- matplotlib
- numpy
- scipy

## License
MIT License - see [LICENSE](LICENSE) file for details



