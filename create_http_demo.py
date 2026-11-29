from scapy.all import IP, TCP, Raw, wrpcap

packets = [
    IP(src="192.0.2.50", dst="192.0.2.60")
    / TCP(sport=51515, dport=80, flags="PA", seq=1000, ack=1)
    / Raw(load=b"GET / HTTP/1.1\r\nHost: demo.local\r\n\r\n")
]

wrpcap(r"C:\Snort\test\http_demo.pcap", packets)

print("HTTP test PCAP created successfully!")