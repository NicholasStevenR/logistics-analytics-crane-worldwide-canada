"""
Crane Worldwide Logistics Canada — Project 1
Incoterms 2020 Portfolio Mix & CIP Growth Analysis — Europe-Canada Lane
Chart Pair E (Incoterms & Modal Split) | Seed 1024
Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 1024
NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(SEED)
months = np.arange(1, 25)
month_labels = [
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec",
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec"
]

inco_labels = ['FOB', 'CIP', 'DAP', 'CIF', 'FCA', 'Other']
inco_sizes  = [30, 26, 18, 12, 10, 4]
inco_colors = [NAVY, TEAL, AMBER, SLATE, RED, '#78909C']
explode = (0, 0.07, 0, 0, 0, 0)

ocean_v = np.clip(145 + rng.normal(0, 12, 24), 115, 200)
air_v   = np.clip(48 + np.arange(24)*1.6 + rng.normal(0, 6, 24), 40, 90)
road_v  = np.clip(72 + rng.normal(0, 8, 24), 55, 98)
cip_v   = np.clip(38 + np.arange(24)*2.4 + rng.normal(0, 5, 24), 32, 96)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

ax1.set_facecolor(LGREY)
wedges, texts, autotexts = ax1.pie(
    inco_sizes, labels=inco_labels, colors=inco_colors,
    autopct='%1.0f%%', startangle=125, explode=explode,
    textprops={'fontsize': 8}, pctdistance=0.78)
for at in autotexts:
    at.set_fontsize(7.5)
    at.set_color('white')
ax1.set_title('Incoterms 2020 Portfolio Mix (Q8 Snapshot)', fontsize=10, fontweight='bold', color=NAVY, pad=8)

ax2.set_facecolor(LGREY)
ax2.stackplot(months, ocean_v, air_v, road_v, cip_v,
              labels=['Ocean FCL/LCL', 'Air Cargo', 'Road/Ground', 'CIP Managed'],
              colors=[NAVY, TEAL, SLATE, AMBER], alpha=0.82)
ax2.annotate('CIP Growth\n+2.4 units/mo', xy=(22, np.sum([ocean_v[21], air_v[21], road_v[21], cip_v[21]/2])),
             xytext=(15, 345), fontsize=7, color=AMBER, fontweight='bold',
             arrowprops=dict(arrowstyle='->', color=AMBER, lw=1.0))
ax2.set_title('Modal Split -- 24-Month Stacked Area Trend', fontsize=10, fontweight='bold', color=NAVY, pad=8)
ax2.set_xlabel('Month (24-Month Period)', fontsize=8, color=SLATE)
ax2.set_ylabel('Monthly Shipment Units', fontsize=8, color=SLATE)
ax2.set_xticks(months[::3])
ax2.set_xticklabels(month_labels[::3], fontsize=7)
ax2.tick_params(axis='y', labelsize=7)
ax2.legend(fontsize=7, loc='upper left')
ax2.grid(axis='y', alpha=0.25, color='white')

plt.tight_layout(pad=1.5)
out_path = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out_path, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("chart_p1.png saved ->", out_path)
