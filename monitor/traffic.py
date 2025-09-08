import subprocess
import json
from .isp_state import ISPState
from config import iperf3_server
from utils.logger import log

def run_iperf3(target_ip):
    try:
        cmd = [
            "iperf3", "-c", target_ip, "-t", '300',
            "--json", "--connect-timeout", "1000"
        ]
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        data = json.loads(result.stdout)
        return data['end']['sum_received']['bits_per_second'] / 1e6  
    except Exception as e:
        log(f"[ERROR] iperf3 to {target_ip} failed: {e}")
        return 0.0

def monitor_current_isp():
    server_ip = iperf3_server
    throughput = run_iperf3(server_ip)

    return throughput
