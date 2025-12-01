# Eye - Eye Diagram Visualization Tools

A pure Python toolkit for generating and analyzing eye diagrams (eye patterns) for digital signal analysis.

## Features

✨ **Multiple Visualization Modes**
- Heatmap density plots
- Line overlay plots  
- Contour plots

📊 **Signal Quality Analysis**
- Eye height and width measurements
- Signal-to-noise ratio estimation
- High/low level statistics

🚀 **Easy to Use**
- Pure Python - no compilation required
- Clean, well-documented API
- Multiple working examples included

🎨 **Highly Customizable**
- Various colormaps
- Adjustable resolution and styling
- Export high-quality images

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/eye.git
cd eye

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

```python
from eye_tools import EyeDiagramGenerator, SignalGenerator
import matplotlib.pyplot as plt

# Generate test signal
signal = SignalGenerator.random_binary(num_symbols=1000, samples_per_symbol=20)

# Create eye diagram
eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=20)
eye_gen.plot_heatmap()
plt.show()
```

## Usage Examples

### 1. Basic Eye Diagram

```bash
python start_here.py
```

This creates a simple eye diagram with both heatmap and line overlay visualizations.

### 2. Comprehensive Examples

```bash
python examples_usage.py
```

Shows 6 different usage scenarios:
- Basic usage
- Custom colors and styles
- Signal quality analysis
- Comparing multiple signals
- Loading external data
- Saving plots to files

### 3. Using Your Own Data

```python
import numpy as np
from eye_tools import EyeDiagramGenerator

# Load your signal data
signal = np.loadtxt('your_data.txt')

# Create eye diagram
eye_gen = EyeDiagramGenerator(signal, samples_per_symbol=24)
eye_gen.plot_heatmap(offset=12, cmap='hot')

plt.savefig('my_eye_diagram.png', dpi=300)
plt.show()
```

### 4. Analyze Signal Quality

```python
from eye_tools import analyze_eye_opening

stats = analyze_eye_opening(signal, samples_per_symbol=20)
print(f"Eye height: {stats['eye_height_mean']:.4f}")
print(f"High level: {stats['high_level_mean']:.4f} ± {stats['high_level_std']:.4f}")
print(f"Low level: {stats['low_level_mean']:.4f} ± {stats['low_level_std']:.4f}")
```

## What is an Eye Diagram?

An eye diagram is a visualization technique used in telecommunications and signal processing to assess the quality of digital signals. It overlays multiple signal periods on top of each other, creating a pattern that resembles an eye.

**Key Characteristics:**
- **Eye Opening**: The clear area in the middle - wider/taller = better signal quality
- **Eye Height**: Vertical opening indicating voltage margin
- **Eye Width**: Horizontal opening indicating timing margin
- **Crossing Points**: Where signal transitions between states occur

A well-formed "open" eye indicates clean signal transmission, while a "closed" eye suggests problems like noise, jitter, or intersymbol interference.

## API Reference

### EyeDiagramGenerator

Main class for creating eye diagrams.

```python
eye_gen = EyeDiagramGenerator(signal, samples_per_symbol)
```

**Methods:**
- `plot_overlay()` - Line overlay visualization
- `plot_heatmap()` - Density heatmap (most common)
- `plot_contour()` - Contour plot

### SignalGenerator

Generate test signals for demonstration and testing.

```python
SignalGenerator.random_binary(num_symbols, samples_per_symbol, noise_level=0.075)
SignalGenerator.prbs(length, samples_per_symbol, polynomial='7')
```

### analyze_eye_opening()

Analyze signal quality metrics.

```python
stats = analyze_eye_opening(signal, samples_per_symbol, window_size=None, offset=0)
```

## Documentation

- **[QUICK_START.md](QUICK_START.md)** - Detailed usage guide
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete overview and tips

## Requirements

- Python 3.7+
- numpy >= 1.20.0
- scipy >= 1.7.0
- matplotlib >= 3.4.0

## Project Structure

```
eye/
├── eye_tools.py          # Main toolkit (EyeDiagramGenerator, SignalGenerator)
├── start_here.py         # Simple getting started script
├── examples_usage.py     # Comprehensive examples
├── simple_eye_diagram.py # Minimal implementation
├── README.md             # This file
├── QUICK_START.md        # Detailed guide
├── PROJECT_SUMMARY.md    # Complete reference
├── requirements.txt      # Dependencies
└── LICENSE               # MIT License
```

## Examples Gallery

The toolkit generates various styles of eye diagrams:

- **Heatmap Style**: Shows signal density with color intensity
- **Line Overlay**: Individual signal traces overlaid
- **Contour Style**: Density shown as contour lines

Sample output images are included in the examples.

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Acknowledgments

This project was inspired by the [eyediagram library](https://github.com/WarrenWeckesser/eyediagram) by Warren Weckesser, though all code has been written independently from scratch with a focus on pure Python implementation and ease of use.

## Support

For questions, issues, or suggestions, please open an issue on GitHub.

---

**Created:** 2025  
**Author:** sh3qm  
**Status:** Active Development

## Using Your Own Data
For a comprehensive workflow (loading CSV/binary captures, preprocessing, optimizing offset, performance tips, troubleshooting), see **USING_YOUR_DATA.md**.
