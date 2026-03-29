#!/usr/bin/env python3

import random
import time
import json
import socket

class CDUTelemetry:
    """
    Mimics telemetry data for a Dell In-Rack CDU (Cooling Distribution Unit).
    """
    def __init__(self, service_tag="ST-CDU-IR4000"):
        self.service_tag = service_tag
        self.hostname = socket.gethostname()

    def get_status_metrics(self):
        return {
            "cdu_status": "normal",
            "leak_detected": False,
            "pump_speed_rpm": random.randint(1500, 3000)
        }

    def get_thermal_metrics(self):
        return {
            "secondary_coolant_temp_c": round(random.uniform(18.0, 24.0), 1),
            "primary_coolant_temp_c": round(random.uniform(7.0, 15.0), 1)
        }

    def get_fluid_metrics(self):
        return {
            "flow_rate_lpm": round(random.uniform(40.0, 120.0), 1),
            "pressure_psi": round(random.uniform(25.0, 45.0), 1)
        }

    def generate_report(self):
        report = {
            "metadata": {
                "model": "Dell In-Rack CDU",
                "service_tag": self.service_tag,
                "hostname": self.hostname,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            },
            "telemetry": {
                "status": self.get_status_metrics(),
                "thermal": self.get_thermal_metrics(),
                "fluid": self.get_fluid_metrics()
            }
        }
        return report

if __name__ == "__main__":
    telemetry_gen = CDUTelemetry()
    data = telemetry_gen.generate_report()
    print(json.dumps(data))
