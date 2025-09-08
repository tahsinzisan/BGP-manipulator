from netmiko import ConnectHandler 
from config import IBGP_DEVICES, BGP_PREFIX, BGP_NEXT_HOPS
from utils.logger import log

def check_convergence(expected_isp):
    expected_next_hop = BGP_NEXT_HOPS[expected_isp]
    log("[INFO] Starting iBGP convergence check...")
    for dev in IBGP_DEVICES:
        try:
            conn = ConnectHandler(
                device_type="cisco_ios",
                host=dev["host"],
                username=dev["username"],
                password=dev["password"],
            )
            output = conn.send_command(f"show ip bgp {BGP_PREFIX}")
            if expected_next_hop in output:
                log(f"[OK] {dev['host']} has converged.")
            else:
                log(f"[WARN] {dev['host']} has NOT converged.")
            conn.disconnect()
        except Exception as e:
            log(f"[ERROR] Failed to check {dev['host']}: {e}")
