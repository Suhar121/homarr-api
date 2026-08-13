import psutil
import socket


def get_ports():
    connections = psutil.net_connections(kind="inet")

    ports = []

    for connection in connections:
        if not connection.laddr:
            continue

        if connection.status != psutil.CONN_LISTEN:
            continue

        ports.append({
            "protocol": (
                "TCP"
                if connection.type == socket.SOCK_STREAM
                else "UDP"
            ),
            "address": connection.laddr.ip,
            "port": connection.laddr.port,
            "pid": connection.pid,
        })

    return sorted(ports, key=lambda x: x["port"])