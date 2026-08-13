import psutil


def get_battery():
    battery = psutil.sensors_battery()

    if battery is None:
        return {
            "available": False,
            "percent": None,
            "plugged": False,
            "status": "No battery detected",
        }

    return {
        "available": True,
        "percent": round(battery.percent),
        "plugged": battery.power_plugged,
        "status": "Charging" if battery.power_plugged else "Discharging",
    }