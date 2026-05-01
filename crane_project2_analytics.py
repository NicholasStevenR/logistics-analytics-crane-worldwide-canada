"""
Crane Worldwide Logistics Canada — Project 2
Shipment Volume Growth & On-Time Delivery — Trans-Atlantic Lane
Chart Pair A (Shipment Volume & OTD) | Seed 1025
Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 1025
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

vol_base = 390 + np.arange(24) * 5.1
vol_noise = rng.normal(0, 26, 24)
volume = np.clip(vol_base + vol_noise, 340, 640).astype(int)
trend_x = np.polyfit(months, volume, 1)
trend_line = np.polyval(trend_x, months)

otd_base = 95.4
otd_noise = rng.normal(0, 1.3, 24)
otd_rate = np.clip(otd_base + otd_noise, 84, 99.5)
otd_rate[1]  = 87.2
otd_rate[13] = 86.5
target_otd = 95.0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

ax1.set_facecolor(LGREY)
ax1.bar(months, volume, color=TEAL, alpha=0.8, width=0.7, label='Monthly Shipment Volume')
ax1.plot(months, trend_line, color=AMBER, linewidth=2.2, linestyle='--', label='+5.1 units/month trend')
slope = trend_x[0]
ax1.annotate(f'Growth: +{slope:.1f} units/mo', xy=(20, trend_line[19]),
             xytext=(13, trend_line[19] + 45), fontsize=7.5, color=AMBER, fontweight='bold',
             arrowprops=dict(arrowstyle='->', color=AMBER, lw=1.0))
ax1.set_title('Monthly Shipment Volume with Growth Trend', fontsize=10, fontweight='bold', color=NAVY, pad=8)
ax1.set_xlabel('Month (24-Month Period)', fontsize=8, color=SLATE)
ax1.set_ylabel('Shipment Volume (Units)', fontsize=8, color=SLATE)
ax1.set_xticks(months[::3])
ax1.set_xticklabels(month_labels[::3], fontsize=7)
ax1.tick_params(axis='y', labelsize=7)
ax1.legend(fontsize=7, loc='upper left')
ax1.grid(axis='y', alpha=0.35, color='white')

ax2.set_facecolor(LGREY)
ax2.plot(months, otd_rate, color=NAVY, linewidth=2.2, marker='o', markersize=3.5, label='OTD Rate (%)')
ax2.axhline(target_otd, color=AMBER, linestyle='--', linewidth=1.5, label='95% OTD Target')
ax2.fill_between(months, 89, otd_rate,
                 where=(otd_rate < 89), color=RED, alpha=0.18, label='Alert Zone (<89%)')
ax2.axhline(89, color=RED, linestyle=':', linewidth=1.0)
ax2.annotate('Atlantic Winter\nStorm (Feb Y1)', xy=(2, otd_rate[1]),
             xytext=(4.5, 85.8), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=1.0))
ax2.annotate('Winter Storm\nRecurrence (Feb Y2)', xy=(14, otd_rate[13]),
             xytext=(16.5, 84.8), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=1.0))
ax2.set_title('On-Time Delivery Rate (%) vs. 95% Target', fontsize=10, fontweight='bold', color=NAVY, pad=8)
ax2.set_xlabel('Month (24-Month Period)', fontsize=8, color=SLATE)
ax2.set_ylabel('OTD Rate (%)', fontsize=8, color=SLATE)
ax2.set_xticks(months[::3])
ax2.set_xticklabels(month_labels[::3], fontsize=7)
ax2.set_ylim(82, 101)
ax2.tick_params(axis='y', labelsize=7)
ax2.legend(fontsize=7, loc='lower right')
ax2.grid(axis='y', alpha=0.35, color='white')

plt.tight_layout(pad=1.5)
out_path = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out_path, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("chart_p2.png saved ->", out_path)
