# Using Your Own Data with the Eye Toolkit

This guide explains how to take raw signal data from files, hardware captures, simulations, or measurement systems and turn it into eye diagrams with analysis.

## 1. Understand What the Toolkit Expects

The toolkit works with a 1D numeric array representing uniformly sampled signal voltages (or logic levels) over time.

Requirements:
- Uniform sampling interval (constant time between samples)
- Sufficient samples per symbol (bit) — typically 10–32
- Enough total symbols for statistical meaning (≥ 500 recommended, ≥ 2000 ideal)

Terminology:
- Symbol: A bit or logic unit (0/1)
- Samples per symbol: How many ADC or capture samples represent one symbol
- UI (Unit Interval): One symbol period (eye diagram x-axis scaled to 0–2 UI)

## 2. Determining `samples_per_symbol`

You MUST know how many samples correspond to one symbol. Ways to determine:
- From acquisition setup (e.g., 2 GS/s sampling a 100 Mbps stream ⇒ 2e9 / 1e8 = 20 samples/symbol)
- From metadata in your capture file
- Estimate by measuring distance between similar rising edges:
  ```python
  import numpy as np
  from scipy.signal import find_peaks
  # Suppose data in array y
  peaks, _ = find_peaks(y, height=(threshold_value))
  diffs = np.diff(peaks)
  samples_per_symbol_est = int(np.median(diffs))
  print(samples_per_symbol_est)
  ```
- If you have a PRBS pattern, pattern repetition length can help validate.

## 3. Loading Data from Various Sources

### 3.1 Text / CSV
```python
import numpy as np
y = np.loadtxt('capture.txt')          # One column numeric
# or for CSV
import pandas as pd
y = pd.read_csv('capture.csv')['voltage'].values
```

### 3.2 Binary (float32)
```python
import numpy as np
y = np.fromfile('capture.bin', dtype=np.float32)
```

### 3.3 Oscilloscope Export (CSV with headers)
Strip header rows:
```python
import pandas as pd
df = pd.read_csv('scope_export.csv', skiprows=HEADER_LINES)
y = df['CH1'].values  # Adjust column name
```

### 3.4 Logic Analyzer (0/1 samples)
If already digital 0/1 samples, optionally lowpass or edge-smooth:
```python
import numpy as np
raw = np.loadtxt('logic_bits.txt', dtype=int)
y = np.repeat(raw, OVERSAMPLE_FACTOR)
```

### 3.5 Simulation (SPICE / MATLAB)
Export time + voltage → ensure uniform sampling:
```python
# If (t, v) are arrays with uniform dt
# If non-uniform, reinterpolate:
from scipy.interpolate import interp1d
uniform_t = np.linspace(t[0], t[-1], len(t))
f = interp1d(t, v, kind='linear')
y = f(uniform_t)
```

## 4. Preprocessing Pipeline (Optional but Helpful)

Common steps:
- DC Offset Removal: `y = y - np.mean(y)`
- Normalization: Scale between 0 and 1 (or -1 and +1)
  ```python
  y = (y - y.min()) / (y.max() - y.min())
  ```
- Light Smoothing (if extremely noisy):
  ```python
  from scipy.signal import savgol_filter
  y = savgol_filter(y, 11, 3)
  ```
- Band-limit to reduce high-frequency noise:
  ```python
  from scipy.signal import butter, filtfilt
  b, a = butter(4, 0.2)  # 0.2 is relative cutoff
  y = filtfilt(b, a, y)
  ```
- Clipping extreme outliers:
  ```python
  y = np.clip(y, y.quantile(0.001), y.quantile(0.999))  # if using pandas Series
  ```

## 5. Creating the Eye Diagram

```python
from eye_tools import EyeDiagramGenerator
samples_per_symbol = 20  # Adjust based on section 2
eye_gen = EyeDiagramGenerator(y, samples_per_symbol)
fig, ax = eye_gen.plot_heatmap(offset=12, cmap='hot')
fig.savefig('eye_diagram.png', dpi=300)
```

### Choosing `offset`
Offset shifts starting sample to improve centering.
Try values from 0 to `samples_per_symbol`*2:
```python
best_offset = None
best_metric = -1
for off in range(0, samples_per_symbol*2):
    stats = analyze_eye_opening(y, samples_per_symbol, offset=off)
    if stats['eye_height_mean'] > best_metric:
        best_metric = stats['eye_height_mean']
        best_offset = off
print('Best offset:', best_offset)
```
Then plot with that offset.

## 6. Memory and Performance Tips

- Large captures: Slice a representative segment
  ```python
  y_segment = y[1_000:101_000]  # Skip initial transients
  ```
- Reduce number of windows for overlay plots: `max_traces=300`
- Heatmap resolution: Lower bins for faster:
  ```python
  eye_gen.plot_heatmap(bins=(120, 120))
  ```
- Convert to float32 to save memory:
  ```python
  y = y.astype('float32')
  ```

## 7. Multi-Channel / Differential Signals

If you have `p` and `n` traces (differential pair):
```python
v_common = (p + n)/2
v_diff = p - n
# Usually use v_diff for eye diagram
samples_per_symbol = KNOWN_VALUE
eye_gen = EyeDiagramGenerator(v_diff, samples_per_symbol)
eye_gen.plot_heatmap()
```

## 8. Handling Non-Uniform Sampling

If sampling jitter or non-uniform timestamps exist, reinterpolate to uniform grid first (see 3.5). Eye diagrams assume uniform sample spacing.

## 9. Working with Jitter and ISI

Advanced (optional): Measure horizontal spread at crossing:
```python
import numpy as np
from eye_tools import EyeDiagramGenerator
# After building windows manually:
# Use windows[:, index_at_crossing] to examine variance
```
You can align edges by detecting transitions and segmenting windows based on transition index rather than fixed window slicing (custom extension outside scope here).

## 10. Using Extremely Large Datasets (>10M Samples)

Strategies:
- Process in chunks: accumulate histogram matrix yourself
- Downsample: keep every Nth sample if oversampled heavily
- Random window sampling:
  ```python
  import numpy as np
  total = len(y)
  window_size = 2 * samples_per_symbol
  positions = np.random.choice(range(0, total - window_size - 1), size=5000, replace=False)
  # Build custom windows list from these positions
  ```

## 11. End-to-End Example

```python
import numpy as np
import pandas as pd
from scipy.signal import butter, filtfilt
import matplotlib.pyplot as plt
from eye_tools import EyeDiagramGenerator, analyze_eye_opening

# 1. Load data
raw_df = pd.read_csv('capture.csv', skiprows=14)  # adjust header lines
y = raw_df['Voltage'].values

# 2. Preprocess
y = y - np.mean(y)          # remove DC
y = (y - y.min())/(y.max() - y.min())  # normalize 0..1
b, a = butter(4, 0.25)
y = filtfilt(b, a, y)

# 3. Determine samples per symbol (known or estimated)
samples_per_symbol = 20

# 4. Build generator
eye_gen = EyeDiagramGenerator(y, samples_per_symbol)

# 5. Optimize offset
best_offset = 0
best_height = -1
for off in range(0, samples_per_symbol*2):
    stats = analyze_eye_opening(y, samples_per_symbol, offset=off)
    if stats['eye_height_mean'] > best_height:
        best_height = stats['eye_height_mean']
        best_offset = off
print('Chosen offset:', best_offset)

# 6. Plot
fig, ax = eye_gen.plot_heatmap(offset=best_offset, bins=(220, 220), cmap='plasma')
fig.savefig('eye_diagram_processed.png', dpi=300)
plt.show()
```

## 12. Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| Eye completely closed | Wrong samples_per_symbol or severe ISI | Recalculate samples_per_symbol, preprocess filter |
| Double/misaligned eye | Sampling misaligned / offset poor | Sweep `offset` values |
| Extreme noise floor | Capture includes startup transient | Trim initial samples |
| Memory error | Dataset too large | Slice representative portion |
| Vertical scaling odd | DC offset or gain drift | Normalize after DC removal |
| Only a few traces visible | Short dataset | Capture more symbols (≥ 500) |

## 13. Saving and Automating

Batch processing multiple files:
```python
import glob
from eye_tools import EyeDiagramGenerator

for fname in glob.glob('captures/*.csv'):
    y = np.loadtxt(fname)
    eye_gen = EyeDiagramGenerator(y, samples_per_symbol=24)
    fig, _ = eye_gen.plot_heatmap(offset=12, bins=(180,180))
    fig.savefig(f'out/{fname.rsplit("/",1)[-1].replace(".csv","_eye.png")}', dpi=200)
```

## 14. Extending Further

Ideas:
- Add jitter histogram at crossing points
- Compute BER estimate from eye opening margins
- Multi-level (e.g. PAM4) adaptation: cluster amplitude levels, compute eye heights for each eye
- Real-time streaming update (accumulate histogram matrix incrementally)

## 15. When to Use Which Plot

| Plot Type | Use Case |
|-----------|----------|
| Heatmap   | General assessment, publication-quality density |
| Overlay   | Inspect individual transitions, shape of edges |
| Contour   | Highlight density boundaries, comparative analysis |

## 16. Validating Your Results

Checklist:
- Does the symbol rate match expected timing? (Cross-check with hardware specs)
- Eye height consistent across offsets? (If not, intersymbol interference stronger than expected)
- Noise standard deviation stable across capture segments? (Drift may indicate acquisition issues)

## 17. FAQ

**Q: My data isn't uniform — can I still use this?**  
A: Yes. Reinterpolate to a uniform grid first (Section 3.5).

**Q: I have PAM4 signal (4 levels).**  
A: Normalize, then perform clustering (k-means with k=4) to identify level centers; adapt eye opening computations between adjacent levels.

**Q: Can I generate an eye for only a subsection?**  
A: Slice your array: `sub = y[start:end]` then pass to generator.

**Q: Why do I need ≥ 500 symbols?**  
A: Low symbol counts produce sparse density and misleading opening metrics.

---

You now have a complete workflow from raw data to a meaningful eye diagram and quantitative metrics.

For quick reference, pair this guide with `QUICK_START.md` and examples in `examples_usage.py`.
