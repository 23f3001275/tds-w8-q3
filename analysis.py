# =======================
# Interactive Marimo Notebook
# Author: 23f3001275@ds.study.iitm.ac.in
# Purpose: Demonstrate variable relationships with interactivity
# =======================

import marimo as mo
import numpy as np
import pandas as pd

# -----------------------
# Cell 1: Data Generation
# This cell creates the dataset and exposes variables for other cells.
# -----------------------
@mo.cell
def _():
    np.random.seed(42)
    x = np.linspace(0, 10, 200)
    noise = np.random.normal(0, 1, 200)
    y = 2 * x + noise           # Linear relationship with noise
    df = pd.DataFrame({"x": x, "y": y})
    df.head()
    return df, x, y

# -----------------------
# Cell 2: Interactive Slider Widget
# Slider will influence downstream visualization & summary text.
# -----------------------
@mo.cell
def _(mo):
    slope = mo.ui.slider(start=1, stop=5, step=0.1, value=2.0, label="Adjust slope")
    slope
    return slope


# -----------------------
# Cell 3: Dependent Plot
# Plot recomputes using slider value (dependent on Cell 1 & 2).
# -----------------------
@mo.cell
def _(df, slope):
    import matplotlib.pyplot as plt

    plt.scatter(df["x"], df["y"], alpha=0.5, label="Original Data")
    plt.plot(df["x"], slope.value * df["x"], color="red", label=f"Model: y={slope.value:.2f}x")
    plt.legend()
    plt.title("Data vs. Adjustable Slope Model")
    plt.show()


# -----------------------
# Cell 4: Dynamic Markdown Summary
# Outputs text based on slider value (dependent on Cell 2).
# -----------------------
@mo.cell
def _(slope):
    if slope.value < 2:
        txt = "🔵 Your chosen slope is less steep than the original trend."
    elif slope.value > 2:
        txt = "🔴 Your chosen slope is steeper than the actual trend."
    else:
        txt = "🟢 You matched the true slope of the data!"

    mo.md(f"""
### 📌 Model Interpretation  
- Current Slope: **{slope.value:.2f}**
- Interpretation: **{txt}**
""")


