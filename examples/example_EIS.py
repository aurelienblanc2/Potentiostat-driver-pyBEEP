import os
import logging
from pyBEEP import (
    plot_eis_impedance,
    setup_logging,
    connect_to_potentiostat,
)

setup_logging(level=logging.INFO)

controller = connect_to_potentiostat()

folder = os.path.join("results", "example_EIS")
os.makedirs(folder, exist_ok=True)

# --- Electrochemical Impedance Spectroscopy (EIS) ---
eis_file = os.path.join(folder, "test_EIS.csv")

eis_params = {
    "start_freq": 10000,  # in Hz
    "end_freq": 10,  # in Hz
    "dc_potential": 0,  # in V (Tested with 0V for now)
    "perturbation_potential": 1,  # in V (Tested with 1V for now)
    "point_per_decade": 10,  # Number of frequency to evaluate per decade
}
controller.apply_measurement(
    mode="EIS",
    params=eis_params,
    tia_gain=0,
    filename="test_EIS.csv",
    folder=folder,
)

plot_eis_impedance(eis_file, figpath=eis_file.replace(".csv", ".png"), show=True)
