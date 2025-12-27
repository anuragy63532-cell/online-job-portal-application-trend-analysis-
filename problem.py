# Online Job Portal Application Trend Analysis
# Subject: Statistics (Minor 1)
# Author: Student Project

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# STEP 1: Create Dataset
# -----------------------------

data = {
    "Month": [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ],
    "Applications": [
        1200, 1350, 1500, 1650, 1800, 2100,
        2400, 2600, 2900, 3200, 3500, 4000
    ]
}

df = pd.DataFrame(data)

# -----------------------------
# STEP 2: Growth Analysis
# -----------------------------

df["Monthly Growth"] = df["Applications"].diff()
df["Growth Rate (%)"] = df["Applications"].pct_change() * 100

# -----------------------------
# STEP 3: Statistical Summary
# -----------------------------

mean_apps = df["Applications"].mean()
median_apps = df["Applications"].median()
std_apps = df["Applications"].std()

print("----- Statistical Summary -----")
print("Mean Applications:", mean_apps)
print("Median Applications:", median_apps)
print("Standard Deviation:", std_apps)

# -----------------------------
# STEP 4: Line Chart
# -----------------------------

plt.figure(figsize=(10, 5))
plt.plot(df["Month"], df["Applications"], marker='o')
plt.title("Online Job Applications Trend (Yearly)")
plt.xlabel("Month")
plt.ylabel("Number of Applications")
plt.grid(True)
plt.show()

# -----------------------------
# STEP 5: Growth Rate Chart
# -----------------------------

plt.figure(figsize=(10, 5))
plt.plot(df["Month"], df["Growth Rate (%)"], marker='o')
plt.title("Monthly Growth Rate of Job Applications")
plt.xlabel("Month")
plt.ylabel("Growth Rate (%)")
plt.grid(True)
plt.show()

# -----------------------------
# STEP 6: Market Demand Insight
# -----------------------------

if df["Growth Rate (%)"].mean() > 0:
    print("\nMarket Demand Insight:")
    print("Job market demand is increasing steadily.")
else:
    print("\nMarket Demand Insight:")
    print("Job market demand is declining.")
