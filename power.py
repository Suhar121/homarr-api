import subprocess


def sleep():
    """
    Put the Windows host into sleep mode.
    """
    try:
        subprocess.Popen(
            [
                "rundll32.exe",
                "powrprof.dll,SetSuspendState",
                "0",
                "1",
                "0",
            ],
            creationflags=subprocess.CREATE_NO_WINDOW,
        )

        return {
            "status": "ok",
            "action": "sleep",
            "message": "System is going to sleep",
        }

    except Exception as e:
        return {
            "status": "error",
            "action": "sleep",
            "message": str(e),
        }


def shutdown():
    """
    Shut down the Windows host.
    """
    try:
        subprocess.Popen(
            ["shutdown", "/s", "/t", "0"],
            creationflags=subprocess.CREATE_NO_WINDOW,
        )

        return {
            "status": "ok",
            "action": "shutdown",
            "message": "System is shutting down",
        }

    except Exception as e:
        return {
            "status": "error",
            "action": "shutdown",
            "message": str(e),
        }


def restart():
    """
    Restart the Windows host.
    """
    try:
        subprocess.Popen(
            ["shutdown", "/r", "/t", "0"],
            creationflags=subprocess.CREATE_NO_WINDOW,
        )

        return {
            "status": "ok",
            "action": "restart",
            "message": "System is restarting",
        }

    except Exception as e:
        return {
            "status": "error",
            "action": "restart",
            "message": str(e),
        }


def lock():
    """
    Lock the Windows session.
    """
    try:
        subprocess.Popen(
            ["rundll32.exe", "user32.dll,LockWorkStation"],
            creationflags=subprocess.CREATE_NO_WINDOW,
        )

        return {
            "status": "ok",
            "action": "lock",
            "message": "System is locked",
        }

    except Exception as e:
        return {
            "status": "error",
            "action": "lock",
            "message": str(e),
        }