"""
Simple Eye Diagram Generator - Custom Version
No Cython extension required - pure Python implementation
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import ellip, lfilter


def generate_demo_data(num_symbols, samples_per_symbol):
    """Generate synthetic digital signal data for testing."""
    # Random bit stream
    bits = np.random.randint(0, 2, size=num_symbols)
    
    # Upsample the bit stream
    sig = np.repeat(bits, samples_per_symbol)
    
    # Smooth the edges (convert sharp edges to ramps)
    r = min(5, samples_per_symbol // 2)
    sig = np.convolve(sig, [1./r]*r, mode='same')
    
    # Add noise and apply lowpass filter
    b, a = ellip(4, 0.087, 30, 0.15)
    y = lfilter(b, a, sig + 0.075*np.random.randn(len(sig)))
    
    return y


def simple_eye_diagram(y, window_size, offset=0, title="Eye Diagram"):
    """
    Create a simple eye diagram by overlaying signal windows.
    
    Parameters:
    -----------
    y : array-like
        Input signal samples
    window_size : int
        Number of samples per window (typically 2x samples per symbol)
    offset : int
        Number of initial samples to skip
    title : str
        Plot title
    """
    plt.figure(figsize=(10, 6))
    
    start = offset
    count = 0
    while start + window_size < len(y):
        end = start + window_size
        window = y[start:end+1]
        plt.plot(window, 'c', alpha=0.3, linewidth=0.5)
        start = end
        count += 1
    
    plt.title(f"{title} ({count} overlays)")
    plt.xlabel("Sample Index")
    plt.ylabel("Amplitude")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    return plt.gcf()


def heatmap_eye_diagram(y, window_size, offset=0, bins=200, title="Eye Diagram (Heatmap)"):
    """
    Create a heatmap-style eye diagram showing density of overlapping traces.
    
    Parameters:
    -----------
    y : array-like
        Input signal samples
    window_size : int
        Number of samples per window
    offset : int
        Number of initial samples to skip
    bins : int
        Number of bins for the 2D histogram
    title : str
        Plot title
    """
    # Collect all the windowed segments
    all_windows = []
    start = offset
    while start + window_size < len(y):
        end = start + window_size
        all_windows.append(y[start:end+1])
        start = end
    
    if not all_windows:
        print("Not enough data for eye diagram")
        return
    
    # Convert to array for easier manipulation
    windows = np.array(all_windows)
    
    # Create 2D histogram
    x_vals = np.tile(np.arange(window_size + 1), (len(windows), 1)).flatten()
    y_vals = windows.flatten()
    
    plt.figure(figsize=(12, 7))
    plt.hexbin(x_vals, y_vals, gridsize=bins, cmap='hot', mincnt=1)
    plt.colorbar(label='Count')
    plt.title(title)
    plt.xlabel("Sample Index")
    plt.ylabel("Amplitude")
    plt.grid(True, alpha=0.3, color='white', linewidth=0.5)
    plt.tight_layout()
    return plt.gcf()


if __name__ == "__main__":
    print("Generating Eye Diagram Demo...")
    
    # Generate test data
    num_symbols = 5000
    samples_per_symbol = 24
    
    print(f"Creating signal with {num_symbols} symbols, {samples_per_symbol} samples per symbol")
    y = generate_demo_data(num_symbols, samples_per_symbol)
    
    # Create simple line-based eye diagram
    print("Creating line-based eye diagram...")
    simple_eye_diagram(y, 2*samples_per_symbol, offset=16, title="Eye Diagram - Line Overlay")
    
    # Create heatmap eye diagram
    print("Creating heatmap eye diagram...")
    heatmap_eye_diagram(y, 2*samples_per_symbol, offset=16, bins=150, title="Eye Diagram - Density Heatmap")
    
    print("\nDone! Displaying plots...")
    plt.show()
