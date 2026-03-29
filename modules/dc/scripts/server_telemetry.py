#!/usr/bin/env python3

import random
import time
import json
import socket

class PowerEdgeR6625Telemetry:
    """
    Mimics telemetry data for a Dell PowerEdge R6625 (AMD EPYC 4th Gen based).
    """
    def __init__(self, service_tag="ST-DR6625-X1"):
        self.service_tag = service_tag
        self.hostname = socket.gethostname()

    def get_system_usage(self):
        # R6625 supports dual AMD EPYC processors (up to 128 cores each)
        return {
            "cpu_utilization_pct": round(random.uniform(5.0, 85.0), 2),
            "memory_utilization_pct": round(random.uniform(20.0, 60.0), 2),
            "storage_io_ps": random.randint(100, 5000)
        }

    def get_thermal_metrics(self):
        # Typical rack server temperatures in Celsius
        return {
            "inlet_temp_c": round(random.uniform(20.0, 25.0), 1),
            "exhaust_temp_c": round(random.uniform(35.0, 50.0), 1),
            "cpu_1_temp_c": round(random.uniform(40.0, 70.0), 1),
            "cpu_2_temp_c": round(random.uniform(40.0, 70.0), 1),
            "fan_speed_rpm": [random.randint(4000, 12000) for _ in range(6)]
        }

    def get_power_metrics(self):
        # R6625 power consumption varies based on load
        return {
            "power_consumption_watts": random.randint(250, 800),
            "voltage_input_v": round(random.uniform(220.0, 240.0), 1),
            "psu_status": "redundant_online"
        }

    def generate_report(self):
        report = {
            "metadata": {
                "model": "PowerEdge R6625",
                "service_tag": self.service_tag,
                "hostname": self.hostname,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            },
            "telemetry": {
                "system": self.get_system_usage(),
                "thermal": self.get_thermal_metrics(),
                "power": self.get_power_metrics()
            }
        }
        return report

if __name__ == "__main__":
    telemetry_gen = PowerEdgeR6625Telemetry()
    data = telemetry_gen.generate_report()
    print(json.dumps(data))
