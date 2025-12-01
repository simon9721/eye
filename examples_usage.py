"""
Example: Using Your Own Signal Data
====================================

This script shows different ways to create eye diagrams with your own data.
"""

import numpy as np
import matplotlib.pyplot as plt
from eye_tools import EyeDiagramGenerator, SignalGenerator, analyze_eye_opening


def example1_basic():
    """Example 1: Most basic usage"""
    print("\n" + "="*60)
    print("Example 1: Basic Eye Diagram")
    print("="*60)
    
    # Generate some test data
    signal = SignalGenerator.random_binary(num_symbols=1000, samples_per_symbol=20)
    
    # Create eye diagram
    eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=20)
    eye_gen.plot_heatmap()
    
    print("Created basic heatmap eye diagram")


def example2_custom_colors():
    """Example 2: Custom colors and styles"""
    print("\n" + "="*60)
    print("Example 2: Custom Colors and Styles")
    print("="*60)
    
    signal = SignalGenerator.random_binary(num_symbols=2000, samples_per_symbol=25)
    eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=25)
    
    # Create figure with subplots
    fig = plt.figure(figsize=(15, 5))
    
    # Subplot 1: Line overlay with custom color
    plt.subplot(1, 3, 1)
    signal_short = signal[:10000]  # Use subset for faster plotting
    eye_gen_short = EyeDiagramGenerator(signal_short, 25)
    eye_gen_short.plot_overlay(color='lime', alpha=0.4, max_traces=100)
    
    # Subplot 2: Hot colormap
    plt.subplot(1, 3, 2)
    eye_gen.plot_heatmap(cmap='hot')
    
    # Subplot 3: Plasma colormap
    plt.subplot(1, 3, 3)
    eye_gen.plot_heatmap(cmap='plasma')
    
    plt.tight_layout()
    print("Created eye diagrams with different color schemes")


def example3_with_analysis():
    """Example 3: Eye diagram with quality analysis"""
    print("\n" + "="*60)
    print("Example 3: Eye Diagram with Quality Analysis")
    print("="*60)
    
    # Create signal with some degradation
    signal = SignalGenerator.random_binary(
        num_symbols=3000, 
        samples_per_symbol=30,
        noise_level=0.15  # Higher noise
    )
    
    # Analyze eye opening
    stats = analyze_eye_opening(signal, samples_per_symbol=30, offset=15)
    
    # Print analysis
    print("\nSignal Quality Metrics:")
    print(f"  Eye Height (mean): {stats['eye_height_mean']:.4f}")
    print(f"  Eye Height (min):  {stats['eye_height_min']:.4f}")
    print(f"  High Level: {stats['high_level_mean']:.4f} ± {stats['high_level_std']:.4f}")
    print(f"  Low Level:  {stats['low_level_mean']:.4f} ± {stats['low_level_std']:.4f}")
    print(f"  Number of Windows: {stats['num_windows']}")
    
    # Calculate signal-to-noise ratio estimate
    snr_estimate = stats['eye_height_mean'] / (stats['high_level_std'] + stats['low_level_std'])
    print(f"  SNR Estimate: {snr_estimate:.2f}")
    
    # Create eye diagram with analysis in title
    eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=30)
    fig, ax = eye_gen.plot_heatmap(offset=15)
    
    # Add analysis to title
    title = f"Eye Diagram - Height: {stats['eye_height_mean']:.3f}, SNR: {snr_estimate:.2f}"
    ax.set_title(title, fontsize=12, fontweight='bold')
    
    print("Created eye diagram with quality metrics")


def example4_compare_signals():
    """Example 4: Compare multiple signals"""
    print("\n" + "="*60)
    print("Example 4: Comparing Different Signal Qualities")
    print("="*60)
    
    samples_per_symbol = 25
    
    # Create three signals with different noise levels
    signals = {
        'Clean': SignalGenerator.random_binary(1500, samples_per_symbol, noise_level=0.03),
        'Moderate': SignalGenerator.random_binary(1500, samples_per_symbol, noise_level=0.10),
        'Noisy': SignalGenerator.random_binary(1500, samples_per_symbol, noise_level=0.20),
    }
    
    # Create comparison plot
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    
    for idx, (label, signal) in enumerate(signals.items()):
        plt.sca(axes[idx])
        
        # Create eye diagram
        eye_gen = EyeDiagramGenerator(signal, samples_per_symbol)
        eye_gen.plot_heatmap(offset=12, cmap='hot')
        
        # Analyze
        stats = analyze_eye_opening(signal, samples_per_symbol, offset=12)
        
        # Update title with metrics
        axes[idx].set_title(
            f"{label} Signal\nEye Height: {stats['eye_height_mean']:.3f}",
            fontsize=11, fontweight='bold'
        )
        
        print(f"  {label}: Eye height = {stats['eye_height_mean']:.4f}")
    
    plt.tight_layout()
    print("Created comparison of different signal qualities")


def example5_from_file():
    """Example 5: Load data from file (simulated)"""
    print("\n" + "="*60)
    print("Example 5: Using External Data")
    print("="*60)
    
    # Simulate loading data from file
    # In real usage, you would do:
    # signal = np.loadtxt('your_data.txt')
    # or
    # signal = np.load('your_data.npy')
    # or
    # import pandas as pd
    # signal = pd.read_csv('your_data.csv')['voltage'].values
    
    # For demo, we'll create data
    signal = SignalGenerator.prbs(length=2000, samples_per_symbol=28)
    
    print(f"  Loaded signal with {len(signal)} samples")
    
    # Create eye diagram
    eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=28)
    eye_gen.plot_contour(offset=14, levels=20, cmap='viridis')
    
    print("Created eye diagram from 'loaded' data")
    print("\n  To use your own data:")
    print("    signal = np.loadtxt('your_file.txt')")
    print("    eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=N)")
    print("    eye_gen.plot_heatmap()")


def example6_save_plots():
    """Example 6: Save plots to files"""
    print("\n" + "="*60)
    print("Example 6: Saving Eye Diagrams to Files")
    print("="*60)
    
    signal = SignalGenerator.random_binary(2000, 30)
    eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=30)
    
    # Create and save heatmap
    fig1, ax1 = eye_gen.plot_heatmap(offset=15)
    fig1.savefig('eye_diagram_heatmap.png', dpi=300, bbox_inches='tight')
    print("  Saved: eye_diagram_heatmap.png")
    
    # Create and save overlay
    fig2, ax2 = eye_gen.plot_overlay(offset=15, max_traces=300)
    fig2.savefig('eye_diagram_overlay.png', dpi=300, bbox_inches='tight')
    print("  Saved: eye_diagram_overlay.png")
    
    # Don't display these
    plt.close(fig1)
    plt.close(fig2)
    
    print("Saved eye diagrams to files (not displayed)")


if __name__ == "__main__":
    print("\n" + "="*70)
    print(" Eye Diagram Examples - Multiple Usage Scenarios")
    print("="*70)
    
    # Run all examples
    example1_basic()
    example2_custom_colors()
    example3_with_analysis()
    example4_compare_signals()
    example5_from_file()
    example6_save_plots()
    
    print("\n" + "="*70)
    print(" All examples complete! Close the plot windows to exit.")
    print("="*70)
    
    # Show all plots
    plt.show()
