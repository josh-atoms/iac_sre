#!/usr/bin/env python3

import random
import time
import json
import socket

class PDUTelemetry:
    """
    Mimics telemetry data for an APC/Dell PDU.
    """
    def __init__(self, service_tag="ST-PDU-AP8941"):
        self.service_tag = service_tag
        self.hostname = socket.gethostname()

    def get_status_metrics(self):
        return {
            "pdu_status": "normal",
            "internal_temp_c": round(random.uniform(25.0, 35.0), 1)
        }

    def get_power_metrics(self):
        return {
            "input_voltage_v": round(random.uniform(220.0, 240.0), 2),
            "total_power_kw": round(random.uniform(1.2, 4.5), 3),
            "load_percentage": round(random.uniform(30.0, 75.0), 1)
        }

    def get_outlet_metrics(self):
        return [
            {"id": i, "status": "on", "power_w": round(random.uniform(50.0, 400.0), 1)}
            for i in range(1, 9)
        ]

    def generate_report(self):
        report = {
            "metadata": {
                "model": "APC/Dell PDU",
                "service_tag": self.service_tag,
                "hostname": self.hostname,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            },
            "telemetry": {
                "status": self.get_status_metrics(),
                "power": self.get_power_metrics(),
                "outlets": self.get_outlet_metrics()
            }
        }
        return report

if __name__ == "__main__":
    telemetry_gen = PDUTelemetry()
    data = telemetry_gen.generate_report()
    print(json.dumps(data))
