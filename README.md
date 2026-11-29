# Snort & Suricata – Network Intrusion Detection System

![Cybersecurity](https://img.shields.io/badge/Domain-Cybersecurity-blue)
![Snort](https://img.shields.io/badge/IDS-Snort-orange)
![Suricata](https://img.shields.io/badge/IDS-Suricata-red)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

## Project Overview

This project focuses on the installation, configuration, and practical demonstration of two open-source Network Intrusion Detection Systems (IDS): **Snort** and **Suricata**.

The objective is to monitor network traffic, configure custom detection rules, generate controlled test traffic, and analyze alerts produced by both intrusion detection systems.

The project was implemented on a Windows environment.

## Technologies & Tools

- Snort IDS 2.9.20
- Suricata IDS 8.0.7
- Npcap
- Python
- Scapy
- Windows Command Prompt
- PCAP packet analysis

## Key Features

- Installation and configuration of Snort IDS.
- Installation and configuration of Suricata IDS.
- Creation of custom network detection rules.
- ICMP ping detection.
- Repeated ICMP request detection.
- TCP SYN pattern detection using Snort.
- HTTP GET request detection using Snort.
- HTTP test URI detection using Suricata.
- Python-based PCAP generation using Scapy.
- Analysis of detection alerts and log files.

## Detection Demonstrations

| IDS Tool | Detection Demonstration |
|---|---|
| Snort | ICMP ping detection |
| Snort | TCP SYN scan-pattern detection |
| Snort | ICMP flood-pattern detection |
| Snort | HTTP GET request detection |
| Suricata | ICMP ping detection |
| Suricata | Repeated ICMP request detection |
| Suricata | Harmless HTTP test URI detection |

## How It Works

1. Install and configure the IDS tools.
2. Configure custom detection rules.
3. Generate controlled network traffic or simulated PCAP files.
4. Process the traffic through Snort or Suricata.
5. Observe and analyze the generated alerts.
6. Verify the results using console output and log files.

## Project Documentation

The complete project documentation includes:

- Installation and configuration steps.
- Custom detection rules.
- Practical demonstrations.
- Screenshots of detection outputs.
- Results and observations.
- Troubleshooting notes.

[View Complete Project Documentation](Project_Documentation_GitHub.pdf)

## Important Notes

- PCAP demonstrations use controlled, simulated test traffic.
- Detection alerts indicate rule matches and do not automatically establish malicious activity.
- The HTTP phishing-demo URI is a harmless test string.
- TCP SYN and repeated ICMP alerts are demonstration patterns, not proof of an actual attack.

## Author

**Vandana Prajapati**  

Master of Technology (Computer Science and Engineering)  
Navrachana University, Vadodara

## Learning Outcomes

- Understanding network-based intrusion detection systems.
- Writing and configuring custom IDS detection rules.
- Analyzing ICMP, TCP and HTTP traffic.
- Generating and replaying PCAP files using Python and Scapy.
- Troubleshooting IDS configuration and log-generation issues.
- Comparing Snort and Suricata detection outputs.

## Detection Screenshots

### Snort IDS

**ICMP Ping Detection**

![Snort ICMP Detection](screenshots/snort_icmp_detection.png)

**HTTP GET Detection**

![Snort HTTP Detection](screenshots/snort_http_detection.png)

### Suricata IDS

**ICMP Ping Detection**

![Suricata ICMP Detection](screenshots/suricata_icmp_detection.png)

**HTTP Test URI Detection**

![Suricata HTTP Detection](screenshots/suricata_http_detection.png)

## Disclaimer

This project is developed for educational purposes and authorized cybersecurity testing only. Always obtain permission before monitoring or testing networks.

---

**If you find this project useful, consider giving the repository a star!**
