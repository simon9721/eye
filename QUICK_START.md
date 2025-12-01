# Eye Diagram Tools - Quick Start Guide

## What You Have Now

I've created **two custom eye diagram tools** for you:

### 1. `my_eye_diagram.py` - Simple Version
Basic eye diagram generation with:
- Line overlay visualization
- Heatmap density visualization
- Easy to understand and modify

### 2. `custom_eye_tools.py` - Advanced Version
Full-featured tool with:
- **EyeDiagramGenerator** class with multiple plot types:
  - Line overlay
  - Heatmap
  - Contour plots
- **SignalGenerator** class for creating test signals:
  - Random binary sequences
  - PRBS (Pseudo-Random Binary Sequence)
- **Eye opening analysis** function for signal quality metrics

---

## How to Run

### Simple Version:
```powershell
C:/Users/sh3qm/PycharmProjects/eyediagram/.venv/Scripts/python.exe my_eye_diagram.py
```

### Advanced Version:
```powershell
C:/Users/sh3qm/PycharmProjects/eyediagram/.venv/Scripts/python.exe custom_eye_tools.py
```

---

## How to Make Your Own Version

### Basic Example - Create Your Own Eye Diagram:

```python
import numpy as np
import matplotlib.pyplot as plt
from custom_eye_tools import EyeDiagramGenerator, SignalGenerator

# Step 1: Generate or load your signal data
signal = SignalGenerator.random_binary(
    num_symbols=1000,      # Number of data bits
    samples_per_symbol=20  # Samples per bit
)

# OR load your own data:
# signal = np.loadtxt('my_signal_data.txt')

# Step 2: Create eye diagram generator
eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=20)

# Step 3: Create your preferred visualization
eye_gen.plot_heatmap(offset=10, cmap='hot')  # Heatmap style
# OR
# eye_gen.plot_overlay(offset=10, color='cyan')  # Line overlay
# OR
# eye_gen.plot_contour(offset=10, cmap='viridis')  # Contour plot

plt.show()
```

### Analyze Signal Quality:

```python
from custom_eye_tools import analyze_eye_opening

stats = analyze_eye_opening(signal, samples_per_symbol=20)
print(f"Eye height: {stats['eye_height_mean']:.4f}")
print(f"High level: {stats['high_level_mean']:.4f}")
print(f"Low level: {stats['low_level_mean']:.4f}")
```

---

## Understanding the Parameters

### Key Parameters:

- **`num_symbols`**: Number of data bits/symbols in your signal
- **`samples_per_symbol`**: How many samples represent one bit (higher = more detail)
- **`window_size`**: Width of each eye window (typically 2× samples_per_symbol to show 2 bit periods)
- **`offset`**: Starting position in the signal (use this to "center" the eye opening)

### The "Eye" in Eye Diagram:

The "eye" is the clear opening in the middle of the diagram:
- **Wider eye** = better timing margin (easier to sample correctly)
- **Taller eye** = better voltage margin (clearer high/low distinction)
- **Closed eye** = poor signal quality (intersymbol interference, noise)

---

## Customization Ideas

### 1. Change Colors:
```python
# Heatmap with different colormap
eye_gen.plot_heatmap(cmap='plasma')  # or 'viridis', 'coolwarm', 'jet'

# Line overlay with custom color
eye_gen.plot_overlay(color='lime', alpha=0.5)
```

### 2. Adjust Resolution:
```python
# Higher resolution heatmap
eye_gen.plot_heatmap(bins=(300, 300))  # default is (200, 200)
```

### 3. Control Number of Traces:
```python
# Show fewer traces for cleaner overlay
eye_gen.plot_overlay(max_traces=200)
```

### 4. Use Your Own Data:
```python
# Load from file
signal = np.loadtxt('your_data.txt')

# Or use existing array
signal = your_measurement_data

# Create eye diagram
eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=16)
eye_gen.plot_heatmap()
plt.show()
```

---

## What About the Original Package?

The original `eyediagram` package requires:
- **C++ compiler** (Visual Studio Build Tools)
- **Cython compilation** of the `brescount.pyx` module

Our custom versions work **without compilation** - pure Python!

To build the original (if you install VS Build Tools):
```powershell
python setup.py build_ext --inplace
python -m pip install -e .
```

---

## Troubleshooting

### No plots showing?
- Make sure matplotlib is installed: `pip install matplotlib`
- Check if plots are appearing behind other windows
- Try adding `plt.show()` at the end

### ImportError?
- Run scripts from the project directory
- Make sure virtual environment is activated

### Want to save plots instead of displaying?
```python
fig, ax = eye_gen.plot_heatmap()
fig.savefig('my_eye_diagram.png', dpi=300, bbox_inches='tight')
```

---

## Next Steps

1. ✅ Run the demo scripts to see eye diagrams in action
2. ✅ Try modifying parameters to see how they affect the visualization
3. ✅ Use your own signal data
4. ✅ Add custom analysis features
5. ✅ Export high-quality plots for reports

Happy eye diagram creating! 👁️📊
