#!/usr/bin/env python3
import socket
import re

ip_pattern = re.compile("^(?:[0-9]{1,3}\\.){3}[0-9]{1,3}$")
port_pattern = re.compile("([0-9]+)-([0-9]+)")

port_min = 0
port_max = 65535

open_ports=[]

while True:
    ip_entered = input("Enter ip address: ")
    if ip_pattern.search(ip_entered):
        print(f"{ip_entered} is a valid ip")
        break
while True:
        print("enter the port range in this format <00>-<00>")
        port_range = input("Enter port range")
        valid_port_range = port_pattern.search(port_range.replace(" "," "))
        if valid_port_range:
            port_min = int(valid_port_range.group(1))
            port_max = (valid_port_range.group(2))
            break

for port in range (port_min, int(port_max) + 1):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            s.connect((ip_entered, port))
            open_ports.append(port)

    except:
        pass

for port in open_ports:
    print(f"Port {port} is open on {ip_entered}")
