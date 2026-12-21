import mesa_reader as mr
import matplotlib.pyplot as plt
import numpy as np

def plot_burst_kippenhahn(history_path, zoom_to_surface=True, depth_to_show=0.05):
    """
    Plots a Kippenhahn diagram optimized for X-ray bursts/subdwarfs.
    
    Parameters:
    - history_path: Path to the MESA history.data file.
    - zoom_to_surface: If True, zooms in on the outer layers where bursts happen.
    - depth_to_show: How much mass (in M_sun) from the surface downwards to display if zooming.
    """
    print(f"Loading MESA history from: {history_path}")
    try:
        h = mr.MesaData(history_path)
    except FileNotFoundError:
        print(f"Error: Could not find {history_path}. Make sure you are pointing to the file inside the LOGS folder.")
        return

    # For rapid bursts, model_number is often better than star_age because 
    # MESA takes very tiny time steps during the burst, which can look like 
    # a single vertical line if plotted against age.
    x_axis = h.model_number
    x_label = 'Model Number'
    
    total_mass = h.star_mass

    fig, ax = plt.subplots(figsize=(12, 8))

    # 1. Plot the outer surface boundary
    ax.plot(x_axis, total_mass, color='black', linewidth=2, label='Surface (Total Mass)')

    # 2. Extract and fill Convective Zones
    # MESA records convective boundaries as mass fractions (q)
    max_zones = 20 
    convection_labeled = False

    for i in range(1, max_zones + 1):
        top_col = f'conv_mx{i}_top'
        bot_col = f'conv_mx{i}_bot'
        
        if top_col in h.bulk_names and bot_col in h.bulk_names:
            top_mass = h.data(top_col) * total_mass
            bot_mass = h.data(bot_col) * total_mass
            
            label = 'Convection Zone' if not convection_labeled else None
            ax.fill_between(x_axis, bot_mass, top_mass, color='lightskyblue', alpha=0.6, label=label)
            convection_labeled = True

    # 3. Formatting the Plot
    ax.set_title('Kippenhahn Diagram: X-ray Burst / Subdwarf Evolution', fontsize=16)
    ax.set_xlabel(x_label, fontsize=14)
    ax.set_ylabel(r'Mass Coordinate ($M_\odot$)', fontsize=14)
    
    # 4. Handle Surface Zooming for Accreted Envelopes
    if zoom_to_surface:
        # Calculate the minimum mass to show on the y-axis
        # We find the maximum total mass reached, and subtract the depth we want to see
        max_m = np.max(total_mass)
        min_m_display = max_m - depth_to_show
        
        ax.set_ylim(min_m_display, max_m + (depth_to_show * 0.05))
        print(f"Zooming to outer {depth_to_show} M_sun of the envelope.")
    else:
        # Show the whole star down to the core
        ax.set_ylim(0, np.max(total_mass) * 1.05)

    ax.legend(loc='upper left', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    
    plt.show()

# --- Execution ---
# You need to run this on the history.data file inside one of your specific log folders.
# Change this path to match where you downloaded the folder.

if __name__ == "__main__":
    path_to_history = 'Xray_burst/LOGS_2p5d_9_Subdwarf/history.data'
    plot_burst_kippenhahn(path_to_history, zoom_to_surface=True, depth_to_show=0.1)

