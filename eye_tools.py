"""
Custom Eye Diagram Tools
========================

A collection of tools to create and customize eye diagrams for signal analysis.
This is a pure Python implementation that doesn't require compiled extensions.

Author: Custom implementation
Based on: eyediagram library by Warren Weckesser
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import ellip, lfilter, butter
from scipy.interpolate import interp1d


class EyeDiagramGenerator:
    """Main class for generating eye diagrams from signal data."""
    
    def __init__(self, signal, samples_per_symbol):
        """
        Initialize the eye diagram generator.
        
        Parameters:
        -----------
        signal : array-like
            The input signal samples
        samples_per_symbol : int
            Number of samples per symbol in the signal
        """
        self.signal = np.array(signal)
        self.samples_per_symbol = samples_per_symbol
        
    def plot_overlay(self, window_size=None, offset=0, max_traces=500, 
                     color='cyan', alpha=0.3, figsize=(12, 7)):
        """
        Create an eye diagram using line overlays.
        
        Parameters:
        -----------
        window_size : int, optional
            Size of each window. Defaults to 2 * samples_per_symbol
        offset : int
            Starting offset in samples
        max_traces : int
            Maximum number of traces to plot (for performance)
        color : str
            Color of the traces
        alpha : float
            Transparency of traces (0-1)
        figsize : tuple
            Figure size (width, height)
        """
        if window_size is None:
            window_size = 2 * self.samples_per_symbol
            
        fig, ax = plt.subplots(figsize=figsize)
        
        start = offset
        count = 0
        
        while start + window_size < len(self.signal) and count < max_traces:
            end = start + window_size
            window = self.signal[start:end+1]
            x = np.linspace(0, 2, len(window))  # Normalize to 0-2 unit intervals
            ax.plot(x, window, color=color, alpha=alpha, linewidth=0.5)
            start = end
            count += 1
        
        ax.set_title(f"Eye Diagram - Line Overlay ({count} traces)", fontsize=14, fontweight='bold')
        ax.set_xlabel("Normalized Time (UI)", fontsize=12)
        ax.set_ylabel("Amplitude", fontsize=12)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_xlim(0, 2)
        plt.tight_layout()
        
        return fig, ax
    
    def plot_heatmap(self, window_size=None, offset=0, bins=(200, 200),
                     cmap='hot', figsize=(12, 7)):
        """
        Create a heatmap-style eye diagram showing density.
        
        Parameters:
        -----------
        window_size : int, optional
            Size of each window. Defaults to 2 * samples_per_symbol
        offset : int
            Starting offset in samples
        bins : tuple of int
            Number of bins for (x, y) dimensions
        cmap : str
            Colormap name
        figsize : tuple
            Figure size (width, height)
        """
        if window_size is None:
            window_size = 2 * self.samples_per_symbol
        
        # Collect all windowed segments
        all_windows = []
        start = offset
        
        while start + window_size < len(self.signal):
            end = start + window_size
            all_windows.append(self.signal[start:end+1])
            start = end
        
        if not all_windows:
            raise ValueError("Not enough data for eye diagram")
        
        windows = np.array(all_windows)
        
        # Create meshgrid for all points
        x_normalized = np.linspace(0, 2, window_size + 1)
        x_vals = np.tile(x_normalized, (len(windows), 1)).flatten()
        y_vals = windows.flatten()
        
        fig, ax = plt.subplots(figsize=figsize)
        
        # Create 2D histogram
        h = ax.hist2d(x_vals, y_vals, bins=bins, cmap=cmap, cmin=1)
        cbar = plt.colorbar(h[3], ax=ax, label='Density (counts)')
        
        ax.set_title(f"Eye Diagram - Heatmap ({len(windows)} windows)", 
                    fontsize=14, fontweight='bold')
        ax.set_xlabel("Normalized Time (UI)", fontsize=12)
        ax.set_ylabel("Amplitude", fontsize=12)
        ax.grid(True, alpha=0.3, color='white', linewidth=0.5)
        ax.set_xlim(0, 2)
        
        plt.tight_layout()
        return fig, ax
    
    def plot_contour(self, window_size=None, offset=0, levels=15,
                     cmap='viridis', figsize=(12, 7)):
        """
        Create a contour-style eye diagram.
        
        Parameters:
        -----------
        window_size : int, optional
            Size of each window
        offset : int
            Starting offset
        levels : int
            Number of contour levels
        cmap : str
            Colormap name
        figsize : tuple
            Figure size
        """
        if window_size is None:
            window_size = 2 * self.samples_per_symbol
        
        # Collect windows
        all_windows = []
        start = offset
        
        while start + window_size < len(self.signal):
            end = start + window_size
            all_windows.append(self.signal[start:end+1])
            start = end
        
        if not all_windows:
            raise ValueError("Not enough data for eye diagram")
        
        windows = np.array(all_windows)
        
        # Create 2D histogram for contour
        x_normalized = np.linspace(0, 2, window_size + 1)
        x_vals = np.tile(x_normalized, (len(windows), 1)).flatten()
        y_vals = windows.flatten()
        
        # Create grid for contour
        bins = 150
        H, xedges, yedges = np.histogram2d(x_vals, y_vals, bins=bins)
        
        # Create meshgrid
        X = (xedges[:-1] + xedges[1:]) / 2
        Y = (yedges[:-1] + yedges[1:]) / 2
        X, Y = np.meshgrid(X, Y)
        
        fig, ax = plt.subplots(figsize=figsize)
        
        contour = ax.contourf(X, Y, H.T, levels=levels, cmap=cmap)
        cbar = plt.colorbar(contour, ax=ax, label='Density')
        
        ax.set_title(f"Eye Diagram - Contour ({len(windows)} windows)",
                    fontsize=14, fontweight='bold')
        ax.set_xlabel("Normalized Time (UI)", fontsize=12)
        ax.set_ylabel("Amplitude", fontsize=12)
        ax.grid(True, alpha=0.3, color='white', linewidth=0.5)
        ax.set_xlim(0, 2)
        
        plt.tight_layout()
        return fig, ax


class SignalGenerator:
    """Generate various types of test signals for eye diagram analysis."""
    
    @staticmethod
    def random_binary(num_symbols, samples_per_symbol, noise_level=0.075):
        """
        Generate a random binary signal with noise.
        
        Parameters:
        -----------
        num_symbols : int
            Number of symbols (bits) to generate
        samples_per_symbol : int
            Samples per symbol
        noise_level : float
            Standard deviation of Gaussian noise
        """
        # Random bits
        bits = np.random.randint(0, 2, size=num_symbols)
        
        # Upsample
        sig = np.repeat(bits, samples_per_symbol)
        
        # Smooth edges
        r = min(5, samples_per_symbol // 2)
        sig = np.convolve(sig, [1./r]*r, mode='same')
        
        # Add noise and filter
        b, a = ellip(4, 0.087, 30, 0.15)
        y = lfilter(b, a, sig + noise_level * np.random.randn(len(sig)))
        
        return y
    
    @staticmethod
    def prbs(length, samples_per_symbol, polynomial='7'):
        """
        Generate a Pseudo-Random Binary Sequence (PRBS).
        
        Parameters:
        -----------
        length : int
            Number of bits to generate
        samples_per_symbol : int
            Samples per symbol
        polynomial : str
            PRBS polynomial order ('7', '15', '23', '31')
        """
        # Simple PRBS-7 implementation
        state = np.ones(7, dtype=int)
        bits = []
        
        for _ in range(length):
            bits.append(state[-1])
            new_bit = (state[6] + state[5]) % 2
            state = np.roll(state, 1)
            state[0] = new_bit
        
        bits = np.array(bits)
        sig = np.repeat(bits, samples_per_symbol)
        
        # Smooth and filter
        r = min(5, samples_per_symbol // 2)
        sig = np.convolve(sig, [1./r]*r, mode='same')
        
        b, a = butter(4, 0.2)
        y = lfilter(b, a, sig + 0.05 * np.random.randn(len(sig)))
        
        return y


def analyze_eye_opening(signal, samples_per_symbol, window_size=None, offset=0):
    """
    Analyze the eye opening characteristics.
    
    Returns statistics about the eye diagram such as:
    - Eye height (vertical opening)
    - Eye width (horizontal opening)
    - Crossing points
    """
    if window_size is None:
        window_size = 2 * samples_per_symbol
    
    # Collect windows
    all_windows = []
    start = offset
    
    while start + window_size < len(signal):
        end = start + window_size
        all_windows.append(signal[start:end+1])
        start = end
    
    windows = np.array(all_windows)
    
    # Calculate statistics at the center of the eye
    center_idx = window_size // 2
    center_samples = windows[:, center_idx]
    
    # Split into high and low levels
    threshold = np.median(center_samples)
    high_samples = center_samples[center_samples > threshold]
    low_samples = center_samples[center_samples <= threshold]
    
    # Eye metrics
    eye_height = np.mean(high_samples) - np.mean(low_samples) if len(high_samples) > 0 and len(low_samples) > 0 else 0
    eye_height_min = np.min(high_samples) - np.max(low_samples) if len(high_samples) > 0 and len(low_samples) > 0 else 0
    
    stats = {
        'eye_height_mean': eye_height,
        'eye_height_min': eye_height_min,
        'high_level_mean': np.mean(high_samples) if len(high_samples) > 0 else 0,
        'low_level_mean': np.mean(low_samples) if len(low_samples) > 0 else 0,
        'high_level_std': np.std(high_samples) if len(high_samples) > 0 else 0,
        'low_level_std': np.std(low_samples) if len(low_samples) > 0 else 0,
        'num_windows': len(windows)
    }
    
    return stats


if __name__ == "__main__":
    print("=" * 60)
    print("Custom Eye Diagram Tools - Demo")
    print("=" * 60)
    
    # Generate test signal
    print("\n1. Generating test signal...")
    num_symbols = 5000
    samples_per_symbol = 24
    signal = SignalGenerator.random_binary(num_symbols, samples_per_symbol)
    print(f"   Signal length: {len(signal)} samples")
    print(f"   Symbols: {num_symbols}, Samples/symbol: {samples_per_symbol}")
    
    # Create eye diagram generator
    eye_gen = EyeDiagramGenerator(signal, samples_per_symbol)
    
    # Analyze eye opening
    print("\n2. Analyzing eye opening...")
    stats = analyze_eye_opening(signal, samples_per_symbol, offset=16)
    print(f"   Eye height (mean): {stats['eye_height_mean']:.4f}")
    print(f"   Eye height (min):  {stats['eye_height_min']:.4f}")
    print(f"   High level: {stats['high_level_mean']:.4f} ± {stats['high_level_std']:.4f}")
    print(f"   Low level:  {stats['low_level_mean']:.4f} ± {stats['low_level_std']:.4f}")
    
    # Create different visualizations
    print("\n3. Creating visualizations...")
    print("   - Line overlay eye diagram")
    eye_gen.plot_overlay(offset=16)
    
    print("   - Heatmap eye diagram")
    eye_gen.plot_heatmap(offset=16, cmap='hot')
    
    print("   - Contour eye diagram")
    eye_gen.plot_contour(offset=16, cmap='plasma')
    
    print("\n4. Displaying plots...")
    print("=" * 60)
    plt.show()
