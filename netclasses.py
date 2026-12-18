import json, sys, shutil
pro = sys.argv[1]
shutil.copy(pro, pro + ".bak2")
d = json.load(open(pro))
ns = d["net_settings"]

def rgba(c):
    return "rgba(%d, %d, %d, %.3f)" % c if c else "rgba(0, 0, 0, 0.000)"

def nc(pri, name, w, clr, via=(0.6, 0.3), dp=(0.2, 0.25), color=None):
    return {"name": name, "priority": pri,
            "track_width": w, "clearance": clr,
            "via_diameter": via[0], "via_drill": via[1],
            "diff_pair_width": dp[0], "diff_pair_gap": dp[1], "diff_pair_via_gap": 0.25,
            "microvia_diameter": 0.3, "microvia_drill": 0.1,
            "wire_width": 6, "bus_width": 12, "line_style": 0,
            "pcb_color": rgba(None), "schematic_color": rgba(color)}

new = [
    nc(0,  "PWR_VBUS_UP", 1.0, 0.2, (0.8, 0.4), color=(220, 0, 0, 1)),
    nc(1,  "PWR_VBUS_DN", 0.8, 0.2, (0.8, 0.4), color=(255, 100, 0, 1)),
    nc(2,  "PWR_5V_HDMI", 0.5, 0.2, color=(255, 150, 0, 1)),
    nc(3,  "PWR_3V3",     0.4, 0.2, color=(200, 120, 0, 1)),
    nc(4,  "PWR_1V2",     0.4, 0.2, color=(160, 100, 0, 1)),
    nc(5,  "USB3_SS",     0.2, 0.2, dp=(0.2, 0.15), color=(0, 100, 255, 1)),
    nc(6,  "USB2_DIFF",   0.2, 0.2, dp=(0.2, 0.15), color=(0, 160, 255, 1)),
    nc(7,  "HDMI_TMDS",   0.16, 0.2, dp=(0.16, 0.18), color=(160, 0, 200, 1)),
    nc(8,  "ETH_MDI",     0.16, 0.2, dp=(0.16, 0.18), color=(0, 160, 80, 1)),
    nc(9,  "CC_SBU",      0.15, 0.25, color=(255, 0, 150, 1)),
    nc(10, "SD_BUS",      0.15, 0.15),
    nc(11, "AUDIO",       0.2, 0.25, color=(120, 120, 120, 1)),
    nc(12, "XTAL",        0.15, 0.25),
]

default = [c for c in ns["classes"] if c["name"] == "Default"]
ns["classes"] = default + new
json.dump(d, open(pro, "w"), indent=2)
print("ok,", len(ns["classes"]), "classes; backup at", pro + ".bak2")