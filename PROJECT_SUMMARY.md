# Eye Diagram Project - Summary

## ✅ What's Working

You now have **fully functional eye diagram tools** with three custom scripts:

### 📁 Files Created:

1. **`my_eye_diagram.py`** - Simple starter script
   - Basic line overlay visualization
   - Heatmap density visualization
   - ~100 lines of easy-to-understand code

2. **`custom_eye_tools.py`** - Advanced toolkit (MAIN TOOL)
   - `EyeDiagramGenerator` class with 3 plot types
   - `SignalGenerator` class for test data
   - Eye opening analysis function
   - ~350 lines with full documentation

3. **`examples_usage.py`** - 6 complete usage examples
   - Basic usage
   - Custom colors/styles
   - Quality analysis
   - Signal comparison
   - Loading external data
   - Saving plots to files

4. **`QUICK_START.md`** - Complete user guide

---

## 🚀 How to Run

### Quick Test:
```powershell
# Simple version
C:/Users/sh3qm/PycharmProjects/eyediagram/.venv/Scripts/python.exe my_eye_diagram.py

# Advanced version with analysis
C:/Users/sh3qm/PycharmProjects/eyediagram/.venv/Scripts/python.exe custom_eye_tools.py

# All examples
C:/Users/sh3qm/PycharmProjects/eyediagram/.venv/Scripts/python.exe examples_usage.py
```

---

## 💡 How to Make Your Own Version

### Minimal Example (10 lines):
```python
import numpy as np
import matplotlib.pyplot as plt
from custom_eye_tools import EyeDiagramGenerator, SignalGenerator

# Generate signal
signal = SignalGenerator.random_binary(1000, 20)

# Create and show eye diagram
eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=20)
eye_gen.plot_heatmap()
plt.show()
```

### With Your Own Data:
```python
import numpy as np
from custom_eye_tools import EyeDiagramGenerator

# Load your data (choose one method):
signal = np.loadtxt('my_data.txt')           # From text file
# signal = np.load('my_data.npy')            # From numpy file
# signal = your_measurement_array            # From existing array

# Create eye diagram
eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=24)
eye_gen.plot_heatmap(offset=12, cmap='hot')

# Save it
import matplotlib.pyplot as plt
plt.savefig('my_eye_diagram.png', dpi=300)
plt.show()
```

---

## 📊 What is an Eye Diagram?

An **eye diagram** visualizes digital signal quality by overlaying many signal periods:

```
     ___         ___         ___
    |   |       |   |       |   |    <- Clean signal
____|   |_______|   |_______|   |
    
     ___         ___         ___
    | • |       | • |       | • |    <- Noisy signal
___|• • |_____|• • |_____|• • |
    ^^^^^ "Eye opening"
```

### The "Eye" tells you:
- **Wide open** = Good signal (easy to detect bits correctly)
- **Partially closed** = Degraded signal (noise, interference)
- **Closed** = Bad signal (can't distinguish 0s from 1s)

### Key Measurements:
- **Eye Height**: Vertical opening (voltage margin)
- **Eye Width**: Horizontal opening (timing margin)
- **Crossing Points**: Where 0→1 and 1→0 transitions occur

---

## 🎨 Visualization Options

### 1. Line Overlay
```python
eye_gen.plot_overlay(color='cyan', alpha=0.3, max_traces=500)
```
- Shows individual signal traces
- Good for seeing transitions
- Can be cluttered with many traces

### 2. Heatmap
```python
eye_gen.plot_heatmap(cmap='hot', bins=(200, 200))
```
- Shows density of overlapping signals
- Best for overall quality assessment
- Standard industry visualization

### 3. Contour
```python
eye_gen.plot_contour(levels=15, cmap='viridis')
```
- Shows density as contour lines
- Good for presentations
- Clear visual boundaries

---

## 📈 Analysis Features

### Get Signal Quality Metrics:
```python
from custom_eye_tools import analyze_eye_opening

stats = analyze_eye_opening(signal, samples_per_symbol=20)

print(f"Eye height: {stats['eye_height_mean']:.4f}")
print(f"High level: {stats['high_level_mean']:.4f}")
print(f"Low level: {stats['low_level_mean']:.4f}")
print(f"Noise (high): {stats['high_level_std']:.4f}")
print(f"Noise (low): {stats['low_level_std']:.4f}")
```

---

## 🔧 Common Parameters

### `samples_per_symbol`
Number of samples per data bit
- Higher = more detail, slower
- Typical: 16-32 samples/bit
- Must match your actual data rate

### `window_size`
Width of the eye window in samples
- Usually `2 × samples_per_symbol` (shows 2 bit periods)
- Standard for eye diagrams

### `offset`
Starting position in the signal
- Used to "center" the eye opening
- Try different values (0-50) to optimize view
- Too low/high = misaligned eye

### `cmap` (colormap)
Color scheme for heatmap/contour
- `'hot'`: Black→Red→Yellow→White
- `'viridis'`: Blue→Green→Yellow
- `'plasma'`: Purple→Pink→Yellow
- `'coolwarm'`: Blue→White→Red

---

## 🆚 Original vs Custom Version

### Original `eyediagram` Package:
✅ Uses optimized Cython code (faster)
✅ Bresenham's algorithm for efficiency
❌ Requires C++ compiler to build
❌ More complex to install
❌ Limited to specific Python versions

### Our Custom Version:
✅ **Pure Python** - no compilation needed
✅ **More features** - multiple plot types, analysis
✅ **Better documentation** - examples and guides
✅ **Easier to modify** - all source code readable
✅ **Works immediately** - no build step
⚠️ Slightly slower (but fast enough for most uses)

---

## 🎯 Next Steps

### 1. Try the demos:
```powershell
C:/Users/sh3qm/PycharmProjects/eyediagram/.venv/Scripts/python.exe examples_usage.py
```

### 2. Use with your data:
- Replace the signal generation with your data loading
- Adjust `samples_per_symbol` to match your data
- Experiment with `offset` to center the eye

### 3. Customize:
- Modify colors, sizes, resolution
- Add your own analysis functions
- Save plots automatically
- Create batch processing scripts

### 4. Learn more:
- Read the eye diagram theory in telecommunications textbooks
- Study signal integrity concepts
- Explore SerDes (Serializer/Deserializer) technology

---

## 📝 Tips & Tricks

### Get Better Eye Diagrams:
1. Use enough data (>1000 symbols minimum)
2. Adjust offset to center the eye opening
3. Use heatmap for clearest visualization
4. Higher samples_per_symbol = smoother eye

### Performance:
- Use `max_traces` parameter for line overlays
- Reduce `bins` if plotting is slow
- Process only needed portion of long signals

### Troubleshooting:
- **No plots?** Check if windows are behind other windows
- **Weird shapes?** Verify samples_per_symbol is correct
- **Closed eye?** Signal may have too much noise or ISI

---

## 📚 Resources

### In This Project:
- `QUICK_START.md` - Usage guide
- `custom_eye_tools.py` - Main tool (well commented)
- `examples_usage.py` - 6 working examples

### Learn More About Eye Diagrams:
- Wikipedia: Eye Pattern
- Signal Integrity books
- Oscilloscope eye diagram mode documentation

---

## ✨ Summary

You have a **complete, working eye diagram toolkit** that:
- ✅ Runs immediately (no compilation)
- ✅ Has multiple visualization modes
- ✅ Includes signal quality analysis
- ✅ Works with your own data
- ✅ Is easy to customize and extend

**Start with `examples_usage.py` to see everything in action!**

---

*Created: November 30, 2025*
*Python Environment: 3.14.0 in virtual environment*
*All dependencies installed: numpy, scipy, matplotlib, bokeh*
