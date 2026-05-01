# Project 2: Shipment Volume & On-Time Delivery — Trans-Atlantic Lane Analysis
**Crane Worldwide Logistics Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project tracks consolidated shipment volumes and on-time delivery (OTD) performance across Crane Worldwide Logistics Canada's Trans-Atlantic import lane over a 24-month period. The analysis highlights the impact of seasonal weather disruptions on OTD rates, quantifies a sustained underlying volume growth trend, and frames the operational responses available to a freight coordinator managing North Atlantic routing.

## Chart 1: Monthly Shipment Volume with Growth Trend

The bar chart displays monthly airway bill and ocean bill of lading volumes combined across the Trans-Atlantic corridor for the full 24-month observation window. Individual monthly totals are shown as vertical bars, overlaid with a linear regression trendline that captures the net directional movement in demand.

The trendline slope corresponds to approximately **+5.1 additional shipment units per month**, representing consistent demand expansion from European suppliers into the Canadian market. This growth rate, sustained across both years without a structural reversal, suggests the volume increase is driven by underlying trade activity rather than seasonal restocking cycles.

Month 2 (February, Year 1) and Month 14 (February, Year 2) both show a visible suppression of volume relative to the trendline projection — a pattern consistent with booking delays caused by severe winter weather in the North Atlantic corridor. Carriers operating the Europe-Halifax and Europe-Montreal routings regularly issue force majeure advisories during prolonged North Atlantic storms, which cascades into re-booking queues and deferred departure windows.

## Chart 2: On-Time Delivery Rate with Weather-Event Annotations

The line chart plots monthly OTD percentage against a 95.0% target threshold. Performance remained at or above target for the majority of the 24-month period, with two pronounced exceptions corresponding directly to the February weather events identified in Chart 1.

**February Year 1** recorded an OTD rate of **87.2%**, a decline of approximately 7.8 percentage points below target. The disruption was driven by back-to-back storm systems crossing the North Atlantic in the second and third weeks of February, which caused vessel diversions to Halifax as an alternate port of entry and extended inland transit times to Toronto and Montreal distribution centres.

**February Year 2** followed a nearly identical pattern, with OTD falling to **86.5%** — marginally worse than the prior year — as a winter storm of comparable intensity combined with reduced berth availability at the Port of Montreal during a planned maintenance window at the container terminal. The compounding of weather delay with a capacity constraint produced a slightly deeper OTD trough despite broadly similar atmospheric conditions.

Outside these two February events, OTD performance tracked well, averaging approximately 96.1% across all other months. This consistency confirms that the lane's service quality is structurally sound and that the OTD dips are event-driven rather than symptomatic of systemic carrier or documentation issues.

## Analytical Insights

The February recurrence pattern has direct implications for freight planning. Trans-Atlantic bookings scheduled to arrive in Canadian ports during February should carry a standing contingency buffer: pre-clearing shipments wherever possible under Release Prior to Payment (RPP) provisions, building an additional two to three days of dwell tolerance into delivery commitments to end-customers, and confirming with carriers whether their service contracts include force majeure delay credit provisions.

From a capacity-planning perspective, the +5.1 units/month volume growth trend suggests that within approximately 18 months, the lane's consolidated volume will likely require renegotiation of block space agreements (BSAs) with North Atlantic carriers, or a shift toward dedicated weekly booking windows to protect priority loading during peak demand weeks. Monitoring this trajectory against current BSA ceiling volumes is a forward-looking task that a freight coordinator can flag proactively during quarterly carrier review meetings.

The analysis also illustrates the value of separating structural performance (the trendline) from event-driven variance (the February dips) when reporting OTD metrics to operations management. Presenting a blended annual OTD average that includes February distortions would understate true service quality, while excluding those months entirely would obscure a real and recurring risk that requires contingency planning.

## Skills Demonstrated

This project demonstrates ability to interpret OTD performance data, identify recurring seasonal disruption patterns, and connect operational metrics to freight planning decisions. The trend quantification and weather-event annotation reflect the analytical framing used in carrier performance reviews and shipper reporting. Technical execution used Python with NumPy (seeded random generation, linear regression), Matplotlib (dual-axis bar/line charts), and structured annotation to produce a client-ready visualisation.

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
