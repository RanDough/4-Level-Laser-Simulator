# 4 Level Laser Properties Simulator

This was a fully interactive simulation I made for my Laser Physics class. I must say that this simulation makes learning about how the different parameters of a 4 level laser change different aspects and properties of the output intensity and populations.
I made the simulation as intuitive as possible and even made some user friendly updates for future students learning about 4 level laser. You can see how a 4 Level Laser properties change when there's nothing but pumping and decay, when there's only stimulated emission and when there is a cavity.

## Features

### Adjustable Parameters
**You can fully play with the parameters and see how the different lasers behave at certain combinations.** 
<br>***(some combinations have very unique behaviours)***

- Pumping Rate, `P` 
- Decay Constants, `γ₄₃` `γ₃₂` `γ₂₁`
- Total Population, `N_total`

You can adjust parameters smoothly using the sliders or type exact numbers directly into the input boxes, and use the zoom slider to inspect the early transient buildup in detail.
  
### Laser Cavity
**Shows the behaviour of a laser with stimulated emissions bouncing in a cavity with `Radius` of 0.99m, `Length` of 0.10m and `Refractive Index` of 1.82.**
<br>***(Cavity Parameters can be manually adjusted in ```def cavity_simulation```)***

The Properties displayed are:
- Intensity of Laser (`W/m²`)
- Population Ratio (`N3/N2`)
- Population Inversion (`N3 - N2`)
<br> > over the course of 10µs

### Stimulated Emission
**Shows the behaviour of a laser going through only stimulated emission**

The Properties displayed are:
- Population of `N2` and `N3`
- Intensity of Laser (`W/m²`, with only Stimulated Emission)
<br> > over the course of 10µs

### Without Stimulated Emission
**Shows the behaviour of a laser with nothing but Pumping and decaying**

The Properties displayed are:
- Population of `N1` and `N4`
- Population of `N2` and `N3`
- Population Ratio `N3/N2`
<br> > over the course of 10µs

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


