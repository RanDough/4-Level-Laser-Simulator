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

<p align="center"><img width="1000" alt="Screenshot 2026-12-04 at 11 45 22 PM" src="https://github.com/user-attachments/assets/4f717137-34f4-487d-91d9-3100c0e8b932" /></p>

### Adjustable Atomic Parameters
* **Pumping Rate (`P`)** $P$
* **Upper Pump-to-Metastable Decay (`γ₄₃`)**
* **Upper Laser Level Decay (`γ₃₂`)**
* **Lower Laser Level Drain (`γ₂₁`)**
* **Total Active Atom Density (`N_total`)**


### Interactive Optical Cavity Controls
When **With Cavity Loss** is enabled under **Stimulated Emission**, four cavity sliders appear to control photon lifetime and lasing threshold:
* **Mirror Reflectivities (`R1`, `R2`)**
* **Cavity Length (`L`)** 
* **Refractive Index (`n`)**

### Interesting Laser Properties to Test Out
**Giant Pulse (Gain Switching)**
<br>Builds up slowly, fires one massive isolated spike and drops back down because stimulated emission drains N_3 faster than the slow pump can refill it.
<p align="center"><img height="150" alt="Screenshot 2026-12-04 at 10 44 36 PM" src="https://github.com/user-attachments/assets/87155abf-374b-4f6d-b092-fd0625a80614" /><img height="150" alt="Screenshot 2026-12-04 at 10 44 14 PM" src="https://github.com/user-attachments/assets/fac7791a-edf8-4bc2-9c3c-f69e419a7528" /></p>

**Mirrorless Amplified Emission (Optical Bleaching)**
<br>When there is no Cavity losses, **Intensity** grows into a linear ramp while **Ratio** clamps right onto `1.0` and  N_3 and N_2 equalise.
<p align="center"><img width="600" alt="Mirrorless Amplified Emission" src="https://github.com/user-attachments/assets/b7301be7-810b-482c-9fdc-fd9551949bd5" /></p>

**Atomic Cascade** 
<br>See exactly how the population of each state decays and excites.
<p align="center"><img width="600" alt="Screenshot 2026-12-04 at 10 33 00 PM" src="https://github.com/user-attachments/assets/4c616769-ee77-4499-9a53-83fbf6733df4" /></p>

**Self-Terminating Laser (Lower-Level Bottleneck)**
<br>Fires a tiny startup flash while N_2 is still empty (ratio becomes negative), then chokes off permanently (like a Nitrogen or Copper-Vapor laser)
<p align="center"><img height="150" alt="Screenshot 2026-12-04 at 10 42 51 PM" src="https://github.com/user-attachments/assets/8ede29e8-b03b-4c92-9e8d-35ec707df120" />
<img height="150" alt="Screenshot 2026-12-04 at 10 43 11 PM" src="https://github.com/user-attachments/assets/11776104-60df-44b5-9581-d19e54e78767" />
</p>

and many more....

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



