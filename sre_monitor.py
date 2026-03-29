import subprocess
import json

# List of all your Data Center assets
nodes = {
    "DC-EAST": ["192.168.122.10", "192.168.122.11", "192.168.122.50", "192.168.122.60"],
    "DC-WEST": ["192.168.123.10", "192.168.123.11", "192.168.123.50", "192.168.123.60"]
}


def get_telemetry(ip):
    cmd = f"snmpwalk -v2c -c public {ip} 'NET-SNMP-EXTEND-MIB::nsExtendOutputFull'"
    try:
        output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, timeout=2).decode()
        # Extract JSON from the SNMP string output
        json_str = output.split('STRING: ')[1].strip('" \n')
        # Sometimes SNMP escapes quotes, so we replace them just in case
        json_str = json_str.replace('\\"', '"').replace('\\n', '')
        return json.loads(json_str)
    except:
        return None


# Updated header to accommodate different metric types
print(f"{'REGION':<10} | {'IP':<15} | {'HOSTNAME':<15} | {'STATUS':<8} | {'KEY METRICS'}")
print("-" * 85)

for region, ips in nodes.items():
    for ip in ips:
        data = get_telemetry(ip)
        if data:
            hostname = data['metadata']['hostname']
            model = data['metadata'].get('model', '')

            # 1. Parse CDUs (Cooling Distribution Units)
            if "CDU" in model or "cdu" in hostname:
                flow = data['telemetry'].get('fluid', {}).get('flow_rate_lpm', 0)
                temp = data['telemetry'].get('thermal', {}).get('secondary_coolant_temp_c', 0)
                metrics = f"{flow} LPM  |  {temp} °C"

            # 2. Parse PDUs (Power Distribution Units)
            elif "PDU" in model or "pdu" in hostname:
                p_kw = data['telemetry'].get('power', {}).get('total_power_kw', 0)
                metrics = f"{p_kw * 1000:.0f} W"

            # 3. Parse Standard Servers
            else:
                power = data['telemetry'].get('power', {}).get('power_consumption_watts', "N/A")
                metrics = f"{power} W"

            print(f"{region:<10} | {ip:<15} | {hostname:<15} | [ OK ]   | {metrics}")
        else:
            print(f"{region:<10} | {ip:<15} | {'Offline':<15} | [DOWN]   | ----")