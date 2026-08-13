from fastapi import FastAPI

from battery import get_battery
from cpu import get_cpu
from ram import get_ram
from ports import get_ports
from power import sleep, shutdown, restart, lock


app = FastAPI(
    title="Homarr Host Monitor",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "service": "Homarr Host Monitor",
        "status": "online",
    }


@app.get("/battery")
def battery():
    return get_battery()


@app.get("/cpu")
def cpu():
    return get_cpu()


@app.get("/ram")
def ram():
    return get_ram()


@app.get("/ports")
def ports():
    return get_ports()



@app.post("/power/sleep")
def power_sleep():
    return sleep()


@app.post("/power/shutdown")
def power_shutdown():
    return shutdown()


@app.post("/power/restart")
def power_restart():
    return restart()


@app.post("/power/lock")
def power_lock():
    return lock()