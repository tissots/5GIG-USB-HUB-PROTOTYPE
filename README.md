# 4-Layer USB-C Docking Station PCB (Practice Layout)

A practice 4-layer PCB layout in KiCad for a multi-protocol USB-C docking station. This revision was created as a layout and signal-integrity exercise rather than a production or fabricated hardware release.

![image alt](https://github.com/tissots/5GIG-USB-HUB-PROTOTYPE/blob/bdc49ff1d5343860f5df02bcaeb122070ebc9f97/USB%20HUB%201.0.png)

## Overview

The board explores dense fan-out, mixed-signal floorplanning, and multi-rail power delivery across a compact peripheral footprint:

- Cascaded high-speed USB hub architecture
- DisplayPort Alt-Mode signal path
- Gigabit Ethernet interface
- SD / microSD card interface
- USB audio subsystem
- Multi-rail buck power stages (5V, 3.3V, and 1.2V domains)
- Top and bottom 3D mechanical verification

## Layout Approach

- **Routing order:** Pivoted from an initial power-first attempt to a signal-first workflow, prioritizing high-speed differential fan-out before power zones and low-speed signals.
- **Layer usage:** Kept high-speed pairs primarily on the outer layers over a solid ground reference plane, with split power zones and bottom-side passives used to manage density.
- **Pin and orientation cleanup:** Applied IC rotation and schematic-level polarity swaps where supported to reduce crossovers and via transitions.
- **Mechanical checks:** Inspected top and bottom 3D renders alongside 2D copper views to check connector alignment and board-edge relationships.

## Repository Contents

- `Capture.PNG` - 2D PCB layout view
- `hub pcb 2.PNG` - Secondary 2D PCB layout / copper view
- `USB HUB 1.0.jpg` - Top 3D mechanical render
- `USB HUB 2 1.0.png` - Bottom 3D mechanical render
