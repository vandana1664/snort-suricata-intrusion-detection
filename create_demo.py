from scapy.all import IP, TCP, ICMP, wrpcap

packets = []

# Test 2: Simulated TCP SYN packets
for port in range(1000, 1015):
    packet = (
        IP(src="192.0.2.10", dst="192.0.2.20")
        / TCP(sport=40000 + port, dport=port, flags="S")
    )
    packets.append(packet)

# Test 3: Simulated ICMP echo request packets
for i in range(25):
    packet = (
        IP(src="192.0.2.30", dst="192.0.2.40")
        / ICMP(type=8, id=1234, seq=i)
    )
    packets.append(packet)

wrpcap(r"C:\Snort\test\demo.pcap", packets)

print("Test PCAP created successfully!")
print("TCP SYN packets:", 15)
print("ICMP echo request packets:", 25)