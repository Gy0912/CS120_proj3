import os
import sys
import errno
import time

try:
    from scapy.all import *
except ImportError:
    print("Error: scapy is not installed. Please install it with: pip install scapy")
    print("On Windows, you also need to install Npcap (https://nmap.org/npcap/)")
    sys.exit(1)

# This file is for Node2 only

FIFO_pipe = "./py2cpp"

# Create file if it doesn't exist (Windows doesn't support mkfifo)
if sys.platform == 'win32':
    if not os.path.exists(FIFO_pipe):
        open(FIFO_pipe, 'a').close()
else:
    try:
        os.mkfifo(FIFO_pipe)
    except OSError as oe:
        print(oe)
        if oe.errno != errno.EEXIST:
            raise

# Get the destination IP from config or environment
# You may need to modify this IP address based on your actual NODE2 IP
dst_ip_filter = os.environ.get('NODE2_IP', '10.20.192.149')
print(f"Sniffing ICMP packets for destination IP: {dst_ip_filter}")

while True:
    try:
        print("Waiting for ICMP packet...")
        # Sniff ICMP packets
        pkt = sniff(filter='icmp', count=1, timeout=1)
        
        if len(pkt) == 0:
            continue
            
        if 'IP' not in pkt[0]:
            continue
            
        ip_payload = bytes(pkt[0]['IP'].payload)
        ip_payload_str = ''.join('{:02x}'.format(x)
                                 for x in bytearray(bytes(pkt[0]['IP'].payload)))
        src_ip_addr = str(pkt[0]['IP'].src)
        dst_ip_addr = str(pkt[0]['IP'].dst)

        # first two hex
        icmp_type = ip_payload_str[0:2]
        if icmp_type == "08":
            icmp_type = "3"
        elif icmp_type == "00":
            icmp_type = "4"
        else:
            print("Discard due to invalid icmp type!")
            continue

        # I don't know what the code do, just take it.
        icmp_code = ip_payload_str[2:4]
        # I trust the checksum is correct. QwQ
        icmp_checksum = ip_payload_str[4:8]

        icmp_identifier = ip_payload_str[8:12]
        icmp_seq = ip_payload_str[12:16]
        icmp_seq = str(int(icmp_seq, 16))

        if len(ip_payload_str) == 16:
            print("Discard, I don't like packages with no payload!")
            continue
        icmp_payload = ip_payload_str[16:]

        # hello
        # if "68656c6c6f" not in icmp_payload and icmp_type == "3":
        #     print("Discard due to wrong payload")
        #     continue

        # if src_ip_addr == "192.168.1.1":
        #     print("ignore 192.168.1.1")
        #     continue
        if dst_ip_addr != dst_ip_filter:
            print(f"Not for me (dst: {dst_ip_addr}, expected: {dst_ip_filter})")
            continue
        print(src_ip_addr)
        print(dst_ip_addr)
        print(icmp_seq)
        print(ip_payload_str)

        newString = src_ip_addr + " " + dst_ip_addr + " " + icmp_type + " " + icmp_identifier + " " + icmp_seq + " " + icmp_payload + '\n'
        
        # Write to file (Windows) or FIFO (Linux)
        if sys.platform == 'win32':
            with open(FIFO_pipe, 'w') as pipe:
                pipe.write(newString)
                pipe.flush()
        else:
            pipe = os.open(FIFO_pipe, os.O_WRONLY)
            os.write(pipe, bytes(newString, encoding='ascii'))
            os.close(pipe)
            
    except KeyboardInterrupt:
        print("\nExiting...")
        break
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(0.1)
