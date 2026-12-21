# MESA Kippenhahn Diagram Plotter

A lightweight Python script for generating Kippenhahn diagrams from [MESA](https://docs.mesastar.org/) `history.data` files, tailored for visualizing X-ray bursts and subdwarf evolution.

## Features
- Plots the outer surface boundary (`star_mass`) and convective mixing zones (`conv_mx*_top` / `conv_mx*_bot`) against **Model Number** to clearly resolve rapid burst timescales.
- Supports zooming into the outer accreted envelope or displaying the full stellar profile down to the core.

## Requirements
- Python 3
- `mesa_reader`
- `matplotlib`
- `numpy`

Install the dependencies with:
```bash
pip install mesa_reader matplotlib numpy
```

## Usage
1. Open `mesa_reader_plot.py` and set `path_to_history` to the location of your MESA `history.data` file (inside your simulation's `LOGS` directory).
2. Run the script:
   ```bash
   python mesa_reader_plot.py
   ```

### Function Parameters
`plot_burst_kippenhahn(history_path, zoom_to_surface=True, depth_to_show=0.05)`

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `history_path` | `str` | — | Path to the MESA `history.data` file. |
| `zoom_to_surface` | `bool` | `True` | Zooms in on the outer envelope when `True`; plots the entire star when `False`. |
| `depth_to_show` | `float` | `0.05` | Mass depth below the surface (in solar masses, $M_\odot$) to display when `zoom_to_surface=True`. |