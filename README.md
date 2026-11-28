# Network Automation Script

## Overview
A Python-based netowork automation project designed
to check connectivity across multiple hosts and automatically generate timestamped network reports.

## Tools and Technologies
- Python
- Ubuntu Linux
- Oracle VirtualBox
- Python subprocess module
- Python datetime module
- ICMP and ping
- Linux CLI

## Lab Environment
- Client VM 192.168.10.2
- Server VM: 192.168.10.3
- Test Host: 192.168.10.99
- Internal virtual network

## Features
- Automated connectivity checks across multiple hosts.
- Online and unreachable status detection.
- Timestamped network reports.
- Persistent logging of connectivity results.
- Network outage and recovery testing. 

## How to Run

	python3 network_automation.py

View the generated report:

	cat network_report.txt

## Testing and Results

### Baseline Test
Both virtual machines were reachable while the unused test host was unreachable.

### Network Outage Test
The server network interface was disabled to
simulate a connectivity failure. The script
successfully detected the unreachable server.

### Network Recovery Test
The server network interface was restored.
The script successfully detected restored connectivity.

## Troubleshooting
During development, incorrect ping arguments
caused all host to appear unreachable. Manual
ping tests helped isolate the issue to the Python
script rather than the network configuration.

## Skills Developed
- Python scripting and automation
- Network connectivity testing
- Linux network administation
- Troubleshooting and debugging
- Automated logging and reporting
- Network outage simulation

## Limitations
The scripts uses ICMP to test connectivity.
An unreachable host does not necessarily mean
the device is offline. Firewalls or network 
configuration issues may prevent ping resposnes.

## Future improvements
- Scheduled connectivity checks
- Automated email alerts
- Response time monitoring
- External host configuration files
- Cloud infrastructure monitoring
