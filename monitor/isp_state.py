# monitor/isp_state.py
from collections import deque
from statistics import mean

class ISPState:
    def __init__(self, name, window_size):
        self.name = name
        self.window = deque(maxlen=window_size)

    def add_sample(self, throughput):
        self.window.append(throughput)
        if len(self.window)>5:
            self.window.popleft()

    def average(self):
        if not self.window: 
            return -float('inf')
        return mean(self.window) if self.window else 0

    def minimum(self):
        if len(self.window)<5:
            return -float('inf')
        return min(self.window) 
