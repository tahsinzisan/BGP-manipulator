# main.py
import time
from config import (
    ISP1_NAME, ISP2_NAME,
    INITIAL_LOCAL_PREF, LOCAL_PREF_STEP,
    WINDOW_SIZE, IPERF3_INTERVAL
)
from monitor.traffic import monitor_current_isp
from monitor.isp_state import ISPState
from bgp.exabgp_client import send_bgp_update
from bgp.ibgp_checker import check_convergence
from utils.logger import log

def main():
    # Initialize states
    isp_states = {
        ISP1_NAME: ISPState(ISP1_NAME, WINDOW_SIZE),
        ISP2_NAME: ISPState(ISP2_NAME, WINDOW_SIZE)
    }

    current_isp, other_isp = ISP1_NAME, ISP2_NAME
    current_local_pref = INITIAL_LOCAL_PREF

    while True:
        # Step 1: Monitor current ISP 
        throughput = monitor_current_isp(current_isp, isp_states)
        log(f"[INFO] Throughput to {current_isp}: {throughput:.2f} Mbps")

        # Step 2: Decision logic
        cur_min = isp_states[current_isp].minimum()
        isp_states[current_isp].add_sample(throughput)
        other_min = isp_states[other_isp].minimum()

        log(f"[DEBUG] cur_avg={throughput:.2f}, cur_min={cur_min:.2f}, other_min={other_min:.2f}")
        
        if throughput < cur_min and throughput < other_min:
            # Switch
            log(f"[INFO] Deciding to switch from {current_isp} to {other_isp}")
            current_isp, other_isp = other_isp, current_isp
            current_local_pref += LOCAL_PREF_STEP
            if send_bgp_update(current_isp, current_local_pref):
                time.sleep(5)  # wait before checking convergence
                check_convergence(current_isp)

        time.sleep(IPERF3_INTERVAL)

if __name__ == "__main__":
    main()