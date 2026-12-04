# 4 Level Laser Property Simulator
# Copyright (c) 2026 Saran Kumar
# Licensed under the MIT License. See LICENSE file in the project root.

import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button, RadioButtons, CheckButtons, TextBox
import numpy as np
from scipy.integrate import solve_ivp

# Fixed parameters
h = 6.626e-34    # Planck constant (J·s)
c = 3e8          # Speed of light (m/s)
lambda_laser = 1064e-9  # Wavelength (m)
v = c / lambda_laser  # Transition frequency (Hz)
delta_v = 1.2e11  # Transition linewidth (Hz) for Nd:YAG
hv = h * v       # Photon energy (J)
sigma = 2.8e-23    # Cross-section (m²)
B32 = sigma / hv  # m³/(J·s)
k_B = 1.381e-23       # J/K
T = 300             # K

A32 = ((8 * np.pi * h * v**3) / c**3) * B32 * delta_v

class LaserSimulator:
    def __init__(self):
        self.fig = plt.figure(figsize=(20, 8), num="Laser Dynamics Simulator", facecolor='beige')
        self.fig.suptitle("4 Level Laser Attribute Simulation", fontsize=15, fontweight="bold")
        plt.subplots_adjust(left=0.1, bottom=0.4, top=0.9, hspace=0.4)
        self.fig.text(0.91,0.95,'Made By Saran Kumar \nUniversiti Malaya 2025',fontweight="bold", style='italic', size=6)

        self.ax= plt.subplot()
        
        # Add radio buttons for simulation type
        self.rax = plt.axes([0.1, 0.92, 0.25, 0.07])
        self.radio = RadioButtons(self.rax, ('Without Stimulated Emission', 'Stimulated Emission'))
        
        # Add checkbox for cavity loss 
        self.cavity_ax = plt.axes([0.05, 0.25, 0.20, 0.05])
        self.cavity_check = CheckButtons(self.cavity_ax, ['With Cavity Loss'], [False])
        self.cavity_ax.set_visible(False)  

        # Add checkbox for Spontaneous Emission
        self.spon_ax = plt.axes([0.05, 0.30, 0.20, 0.05])
        self.spon_check = CheckButtons(self.spon_ax, ['With Spontaneous Emission'], [False])
        self.spon_ax.set_visible(False) 
        
        # Add radio buttons for plot type
        self.plot_type_ax = plt.axes([0.65, 0.92, 0.25, 0.07])
        self.plot_type_radio = RadioButtons(self.plot_type_ax, ('Population', 'Intensity', 'Ratio', 'Inversion'))
        
        # Add checkboxes for population selection
        self.population_ax = plt.axes([0.92, 0.45, 0.05, 0.1])
        self.population_check = CheckButtons(self.population_ax, ['N1', 'N2', 'N3', 'N4'], [False, True, True, False])
        self.population_ax.set_visible(True) 
        
        # Add parameter sliders
        self.axcolor = 'darkorange'
        self.slider_axes = [
            plt.axes([0.3, 0.25, 0.6, 0.03], facecolor=self.axcolor),
            plt.axes([0.3, 0.20, 0.6, 0.03], facecolor=self.axcolor),
            plt.axes([0.3, 0.15, 0.6, 0.03], facecolor=self.axcolor),
            plt.axes([0.3, 0.10, 0.6, 0.03], facecolor=self.axcolor),
            plt.axes([0.3, 0.05, 0.6, 0.03], facecolor=self.axcolor)
        ]
        
        slider_specs = [
            ('P (s⁻¹)', 0.1, 1000.0, 50.0, 1e7, '×10⁷'),       # 5e8 s⁻¹
            ('γ₄₃ (s⁻¹)', 0.1, 1000.0, 5.0, 1e7, '×10⁷'),      # 5e7 s⁻¹
            ('γ₃₂ (s⁻¹)', 0.1, 1000.0, 50.0, 1e4, '×10⁴'),      # 5e5 s⁻¹
            ('γ₂₁ (s⁻¹)', 0.1, 1000.0, 5.0, 1e7, '×10⁷'),      # 5e7 s⁻¹
            ('N_total', 0.01, 10000.0, 1.0, 1e20, '×10²⁰') # 1e20 atoms/m³
        ]
        self.multipliers = [spec[4] for spec in slider_specs]
        self.sliders = [
            Slider(ax=ax, label=label, valmin=min_val, valmax=max_val, valinit=init_val)
            
            for ax, (label, min_val, max_val, init_val,_, valfmt) in zip(self.slider_axes,slider_specs)
        ]

        self.text_boxes = []
        for i, slider in enumerate(self.sliders):
            y_pos = 0.25 - (i * 0.05)  # Matches each slider's vertical position
            text_axes = plt.axes([0.91, y_pos, 0.045, 0.03])
            tb = TextBox(text_axes, slider_specs[i][5], initial=str(slider.valinit))
            tb.label.set_position((1.65,0.5))
            tb.on_submit(lambda text, idx=i: self.submit_slider(text, idx))
            self.text_boxes.append(tb)  

        
        # Add cavity parameter sliders (initially hidden)
        self.cavity_slider_axes = [
            plt.axes([0.1, 0.20, 0.1, 0.03], facecolor=self.axcolor),
            plt.axes([0.1, 0.15, 0.1, 0.03], facecolor=self.axcolor),
            plt.axes([0.1, 0.10, 0.1, 0.03], facecolor=self.axcolor),
            plt.axes([0.1, 0.05, 0.1, 0.03], facecolor=self.axcolor)
        ]

        self.cavity_sliders = [
            Slider(ax=ax, label=label, valmin=min_val, valmax=max_val, valinit=init_val)
            for ax, label, min_val, max_val, init_val in zip(
                self.cavity_slider_axes,
                ['R1 (Reflectivity 1)', 'R2 (Reflectivity 2)', 'L (Cavity Length)', 'n (Refractive Index)'],
                [0, 0, 0, 0],
                [1, 1, 3.0, 3.0],
                [0.99, 0.99, 0.1, 1.52]
            )
        ]
        for slider in self.cavity_sliders:
            slider.ax.set_visible(False)

        self.zoom_ax = plt.axes([0.35, 0.33, 0.3, 0.01], facecolor=self.axcolor)
        self.zoom_slider = Slider(
            ax=self.zoom_ax,
            label='Zoom',
            valmin=0,
            valmax=100,
            valinit=70,
            valfmt='%0.0f%%'
        )
        
        # Add reset buttons
        self.reset_ax = plt.axes([0.75, 0.33, 0.1, 0.04])
        self.reset_btn = Button(self.reset_ax, 'Reset Params', color=self.axcolor)
        
        self.reset_zoom_ax = plt.axes([0.75, 0.28, 0.1, 0.04])
        self.reset_zoom_btn = Button(self.reset_zoom_ax, 'Reset Zoom', color=self.axcolor)
        
        # Store full time ranges for each simulation
        self.full_t_stim = None
        self.full_t_relax = None
        
        # Connect events
        for slider in self.sliders:
            slider.on_changed(self.update)
        for slider in self.cavity_sliders:
            slider.on_changed(self.update)
        self.zoom_slider.on_changed(self.update_zoom)
        self.radio.on_clicked(self.update_simulation_type)
        self.cavity_check.on_clicked(self.update_cavity_sliders)
        self.spon_check.on_clicked(self.update)
        self.plot_type_radio.on_clicked(self.update_plot_type)
        self.population_check.on_clicked(self.update)
        self.reset_btn.on_clicked(self.reset_sliders)
        self.reset_zoom_btn.on_clicked(self.reset_zoom)
        
        # Initial update
        self.update(None)
    
    def submit_slider(self, text, idx):
        try:
            val = float(text)
            val = max(self.sliders[idx].valmin, min(self.sliders[idx].valmax, val))
            self.sliders[idx].set_val(val)
        except ValueError:
            pass

    def update_simulation_type(self, label):
        # Show/hide checkboxes based on simulation type
        if label == 'Stimulated Emission':
            self.cavity_ax.set_visible(True)
            self.spon_ax.set_visible(True)
            # Update slider visibility based on cavity checkbox
            self.update_cavity_sliders(None)
        else:
            self.cavity_ax.set_visible(False)
            self.spon_ax.set_visible(False)
            for slider in self.cavity_sliders:
                slider.ax.set_visible(False)
        self.fig.canvas.draw_idle()
        self.update(None)
        #Made by Saran Kumar, Universiti Malaya 2025
        
    def update_plot_type(self, label):
        if label == 'Population':
            self.population_ax.set_visible(True)
        else:
            self.population_ax.set_visible(False)
        self.update(None)

    def update_cavity_sliders(self, event):
        if self.radio.value_selected == 'Stimulated Emission' and self.cavity_check.get_status()[0]:
            for slider in self.cavity_sliders:
                slider.ax.set_visible(True)
        else:
            for slider in self.cavity_sliders:
                slider.ax.set_visible(False)
        self.fig.canvas.draw_idle()
        self.update(None)

    def reset_sliders(self, event):
        # Reset main sliders
        for slider in self.sliders:
            slider.reset()
        
        # Reset cavity sliders if visible
        if any(slider.ax.get_visible() for slider in self.cavity_sliders):
            for slider in self.cavity_sliders:
                slider.reset()
        
        self.update(None)

    def reset_zoom(self, event):
        self.zoom_slider.reset()
        self.update_zoom(None)
        self.update(None)  # Add this to refresh the plot
    
    def get_params(self):
        return [slider.val * mult for slider, mult in zip(self.sliders, self.multipliers)]
    
    def get_zoom_factor(self):
        return 5 ** (-4 * (1 - self.zoom_slider.val / 100.0))
    
    def update_zoom(self, event):
        zoom_factor = self.get_zoom_factor()
        sim_type = self.radio.value_selected
        
        if sim_type == 'Stimulated Emission' and self.full_t_stim is not None:
            full_t = self.full_t_stim
            t_range = (full_t[0], full_t[0] + (full_t[-1] - full_t[0]) * zoom_factor)
            self.ax.set_xlim(t_range)
            
        elif sim_type == 'Without Stimulated Emission' and self.full_t_relax is not None:
            full_t = self.full_t_relax
            t_range = (full_t[0], full_t[0] + (full_t[-1] - full_t[0]) * zoom_factor)
            self.ax.set_xlim(t_range)
        
        self.fig.canvas.draw_idle()
    
    def stimulated_simulation(self, P, gamma43, gamma32, gamma21, N_total, with_cavity=False):
        
        t_span = (0, 0.1e-4)
        t_eval = t_span[1] * (np.linspace(0, 1, 2000) ** 3) 
        t_ns = t_eval * 1e6
        self.full_t_stim = t_ns

        def laser_system(t, y,):
            N1, N2, N3, N4, I = y
            with_cavity = self.cavity_check.get_status()[0]
            with_spon = self.spon_check.get_status()[0]
            
            # Common terms
            dN4 = P * N1 - gamma43 * N4
            stim_term = B32 * (N3 - N2) * I/c
            
            # Spontaneous emission terms 
            spon_term = A32*N3 if with_spon else 0
            spon_term_I = (c * hv * A32 * N3) if with_spon else 0
            
            if with_cavity:
                R1 = self.cavity_sliders[0].val
                R2 = self.cavity_sliders[1].val
                L = self.cavity_sliders[2].val
                n = self.cavity_sliders[3].val
                tau = (2 * n * L) / (c * (1 - R1*R2))
                alpha = 1 / tau
                
                dN3 = gamma43 * N4 - gamma32 * N3 - stim_term - spon_term
                dN2 = gamma32 * N3 + stim_term - gamma21 * N2 + spon_term
                dN1 = gamma21 * N2 - P * N1
                dI = (c * sigma * (N3 - N2) * I) - (alpha * I) + spon_term_I
            else:
                dN3 = gamma43 * N4 - gamma32 * N3 - stim_term - spon_term
                dN2 = gamma32 * N3 + stim_term - gamma21 * N2 + spon_term
                dN1 = gamma21 * N2 - P * N1
                dI = (c * sigma * (N3 - N2) * I) + spon_term_I
            
            return [dN1, dN2, dN3, dN4, dI]
        I0 = 0.0 if self.spon_check.get_status()[0] else 1e-6
        y0 = [N_total, 0, 0, 0, I0]
        sol = solve_ivp(laser_system, t_span, y0, t_eval=t_eval, method='LSODA', rtol=1e-8, atol=1e-15)
        
        N1 = sol.y[0]
        N2 = sol.y[1]
        N3 = sol.y[2]
        N4 = sol.y[3]
        I = sol.y[4]
        ratio = np.where(N2 > 1e-5 * N_total, N3 / N2, np.nan)
        inversion = N3 - N2
        
        return t_ns, N1, N2, N3, N4, I, ratio, inversion
    
    def nonstimulated_simulation(self, P, gamma43, gamma32, gamma21, N_total):
        E21 = 1.17 * 1.602e-19  # J
        gamma12 = gamma21 * np.exp(-E21/(k_B*T))
        
        t_span = (0, 0.1e-4)
        t_eval = t_span[1] * (np.linspace(0, 1, 2000) ** 3) 
        t_us = t_eval * 1e6
        self.full_t_relax = t_us
    
        def rates(t, y):
            N1, N2, N3, N4 = y
            dN4 = P*N1 - gamma43*N4
            dN3 = gamma43*N4 - gamma32*N3
            dN2 = gamma32*N3 + gamma12*N1 - gamma21*N2
            dN1 = gamma21*N2 - gamma12*N1 - P*N1
            return [dN1, dN2, dN3, dN4]
        
        y0 = [N_total, 0.0, 0.0, 0.0]
        sol = solve_ivp(rates, t_span, y0, t_eval=t_eval, method='BDF')
        
        N1 = sol.y[0]
        N2 = sol.y[1]
        N3 = sol.y[2]
        N4 = sol.y[3]
        ratio = np.where(N2 > 1e-5* N_total, N3 / N2, np.nan)
        I = np.zeros_like(t_us)
        inversion = N3 - N2
        
        return t_us, N1, N2, N3, N4, ratio, I, inversion
    
    def update(self, event):
        P, gamma43, gamma32, gamma21, N_total = self.get_params()
        sim_type = self.radio.value_selected
        plot_type = self.plot_type_radio.value_selected
        for i, (slider, tb) in enumerate(zip(self.sliders, self.text_boxes)):
            new_str = f"{slider.val:.2f}" if i == 4 else f"{slider.val:.1f}"
            if tb.text != new_str:
                tb.set_val(new_str)   

        self.ax.clear()

        if sim_type == 'Stimulated Emission':
            with_cavity = self.cavity_check.get_status()[0]
            with_spon= self.spon_check.get_status()[0]
            t, N1, N2, N3, N4, I, ratio, inversion = self.stimulated_simulation(P, gamma43, gamma32, gamma21, N_total, with_cavity)
            
            if plot_type == 'Population':
                # Get which populations to plot from checkboxes
                show_N1, show_N2, show_N3, show_N4 = self.population_check.get_status()
                
                if show_N1:
                    self.ax.plot(t, N1, label="N₁", linewidth=2, color = 'red')
                if show_N2:
                    self.ax.plot(t, N2, label="N₂", linewidth=2, color = 'orange')
                if show_N3:
                    self.ax.plot(t, N3, label="N₃", linewidth=2, color = 'green')
                if show_N4:
                    self.ax.plot(t, N4, label="N₄", linewidth=2, color = 'blue')
                    
                self.ax.axhline(N_total, linestyle='--', color='gray', label='N_total')
                self.ax.set_ylabel("Population (atoms/m³)")
                self.ax.set_title("Population Levels vs. Time")
                
                
            elif plot_type == 'Intensity':
                self.ax.plot(t, I, color='purple', lw=2, label ='Laser Intensity')
                self.ax.set_ylabel('Intensity (W/m²)')
                self.ax.set_title('Laser Intensity vs Time')
                
            elif plot_type == 'Ratio':
                self.ax.plot(t, ratio, color='teal', lw=2, label='N3/N2')
                self.ax.axhline(1, linestyle='--', color='gray', label='1')
                self.ax.set_ylabel('N3 / N2')
                self.ax.set_title('Population Ratio vs Time')

            elif plot_type == 'Inversion':
                self.ax.plot(t, inversion, label="Population Inversion (N3 - N2)", color="red")
                self.ax.set_ylabel("Population Inversion")
                self.ax.set_title("Population Inversion vs Time")
            self.ax.legend()
            self.ax.grid(True)        
            self.ax.set_xlabel('Time (µs)')
            
        elif sim_type == 'Without Stimulated Emission':
            t, N1, N2, N3, N4, ratio, I, inversion = self.nonstimulated_simulation(P, gamma43, gamma32, gamma21, N_total)
            
            if plot_type == 'Population':
                # Get which populations to plot from checkboxes
                show_N1, show_N2, show_N3, show_N4 = self.population_check.get_status()
                
                if show_N1:
                    self.ax.plot(t, N1, label="N₁", linewidth=2, color = 'red')
                if show_N2:
                    self.ax.plot(t, N2, label="N₂", linewidth=2, color = 'orange')
                if show_N3:
                    self.ax.plot(t, N3, label="N₃", linewidth=2, color = 'green')
                if show_N4:
                    self.ax.plot(t, N4, label="N₄", linewidth=2, color = 'blue')
                    
                self.ax.axhline(N_total, linestyle='--', color='gray', label='N_total')
                self.ax.set_ylabel("Population (atoms/m³)")
                self.ax.set_title("Population Levels vs. Time")
                
            elif plot_type == 'Intensity':
                self.ax.plot(t, I, color='purple', lw=2, label ='Laser Intensity')
                self.ax.set_ylabel('Intensity (W/m²)')
                self.ax.set_title('Laser Intensity vs Time')
                
            elif plot_type == 'Ratio':
                self.ax.plot(t, ratio, color='teal', lw=2, label='N3/N2')
                self.ax.axhline(1, linestyle='--', color='gray', label='1')
                self.ax.set_ylabel('N3 / N2')
                self.ax.set_title('Population Ratio vs Time')

            elif plot_type == 'Inversion':
                self.ax.plot(t, inversion, label="Population Inversion (N3 - N2)", color="red")
                self.ax.set_ylabel("Population Inversion")
                self.ax.set_title("Population Inversion vs Time")
                
            self.ax.set_xlabel('Time (µs)')
            self.ax.legend()
            self.ax.grid(True)    

        self.update_zoom(None)

        if plot_type in ['Intensity', 'Ratio', 'Inversion']:
            y_data = I if plot_type == 'Intensity' else ratio if plot_type == 'Ratio' else inversion
            if len(y_data) > 100:  # Need enough points
                # Get last 10% of data points
                steady_values = y_data[-len(y_data)//10:]
                if np.isclose(steady_values[1],steady_values[-1])==True:
                    steady = True
                    steady_value = np.mean(steady_values)
                else: 
                    steady = False
                
                # Display in plot title
                current_title = self.ax.get_title()
                unit = 'W/m²' if plot_type == 'Intensity' else 'Ratio' if plot_type == 'Ratio' else 'Inversion'
                if steady==True:
                    self.ax.set_title(f"{current_title}\nSteady State: {steady_value:.2e} {unit} (Steady)")
                else:
                    self.ax.set_title(f"{current_title}\nSteady State: No Steady State")                    
        
        self.fig.canvas.draw_idle()
                #Made by Saran Kumar, Universiti Malaya 2025



# Run the simulator
simulator = LaserSimulator()
plt.show()