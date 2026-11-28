import subprocess
from datetime import datetime

hosts = {
	"Client VM": "192.168.10.2",
	"Server VM": "192.168.10.3",
	"Test Host": "192.168.10.99"
}

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print("Network Connectivity Report")
print(timestamp)

with open("network_report.txt", "a") as log:
	log.write(f"\nNetwork Report - {timestamp}\n")

	for name, ip in hosts.items():
		result = subprocess.run(
			["ping", "-c", "2", "-W", "2", ip],
			capture_output=True
		)

		if result.returncode == 0:
			status = "ONLINE"
		else:
			status = "UNREACHABLE"

		message = f"{name} ({ip}): {status}"

		print(message)
		log.write(message + "\n")
