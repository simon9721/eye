"""
START HERE - Your First Eye Diagram
====================================

Run this script to create your first eye diagram in 3 simple steps!
"""

import matplotlib.pyplot as plt
from eye_tools import EyeDiagramGenerator, SignalGenerator

print("\n" + "="*70)
print("  Welcome to Eye Diagram Tools!")
print("="*70)

# STEP 1: Generate a test signal
print("\n[Step 1/3] Generating test signal...")
print("  Creating 2000 symbols with 25 samples per symbol")

signal = SignalGenerator.random_binary(
    num_symbols=2000,
    samples_per_symbol=25,
    noise_level=0.08
)

print(f"  ✓ Generated {len(signal)} samples")

# STEP 2: Create eye diagram generator
print("\n[Step 2/3] Creating eye diagram...")

eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=25)

# STEP 3: Visualize!
print("\n[Step 3/3] Creating visualization...")

# Create a figure with two subplots
fig = plt.figure(figsize=(14, 6))

# Left: Heatmap style (most common)
plt.subplot(1, 2, 1)
eye_gen.plot_heatmap(offset=12, cmap='hot')

# Right: Line overlay style
plt.subplot(1, 2, 2)
eye_gen.plot_overlay(offset=12, color='cyan', alpha=0.4, max_traces=200)

plt.tight_layout()

print("  ✓ Eye diagrams created!")
print("\n" + "="*70)
print("  WHAT YOU SEE:")
print("  - The 'eye' is the clear opening in the middle")
print("  - Wider/taller eye = better signal quality")
print("  - Heatmap (left) shows where traces overlap most (red = hot)")
print("  - Line overlay (right) shows individual signal traces")
print("="*70)
print("\n  Close the plot window to exit.")
print("\n  NEXT STEPS:")
print("  1. Try running: python examples_usage.py")
print("  2. Read: QUICK_START.md")
print("  3. Modify this script with your own data!")
print("="*70 + "\n")

plt.show()
