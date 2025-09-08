
ISP1_NAME = "ISP1"
ISP2_NAME = "ISP2"

BGP_PREFIX = "0.0.0.0/0"
BGP_NEXT_HOPS = {
    ISP1_NAME: "192.0.2.1",
    ISP2_NAME: "192.0.2.2",
}

exabgp_socket = "/tmp/exabgp.api"


INITIAL_LOCAL_PREF = 100
LOCAL_PREF_STEP = 50


iperf3_server = "10.0.1.1"
IPERF3_DURATION = 3
IPERF3_INTERVAL = 5  
WINDOW_SIZE = 5      


IBGP_DEVICES = [
    {"host": "10.100.0.1", "username": "admin", "password": "admin"},
    {"host": "10.100.0.2", "username": "admin", "password": "admin"},
]


LOG_FILE = "agent.log"
