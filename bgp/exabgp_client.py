# bgp/exabgp_client.py
import socket
import json
from config import exabgp_socket, BGP_PREFIX, BGP_NEXT_HOPS
from utils.logger import log

def send_bgp_update(isp_name, local_pref):
    next_hop = BGP_NEXT_HOPS[isp_name]
    message = {
        "neighbor": {
            "route": {
                "announce": {
                    "ipv4": {
                        BGP_PREFIX: {
                            "next-hop": next_hop,
                            "local-preference": local_pref
                        }
                    }
                }
            }
        }
    }
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
            sock.connect(exabgp_socket)
            sock.sendall((json.dumps(message) + "\n").encode())
        log(f"[INFO] Sent BGP update: {isp_name} with local-pref {local_pref}")
        return True
    except Exception as e:
        log(f"[ERROR] Failed to send BGP update: {e}")
        return False
