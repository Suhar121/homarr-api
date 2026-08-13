import psutil


def get_ram():
    memory = psutil.virtual_memory()

    return {
        "percent": memory.percent,
        "total": memory.total,
        "used": memory.used,
        "available": memory.available,
    }