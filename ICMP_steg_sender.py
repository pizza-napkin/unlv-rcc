from scapy.all import IP, ICMP, send
import base64, time

while True:
  # Define target parameters and flag
  target_ip = "1.1.1.1"
  flag = "CTF{1cmp_steg_m4st3r_2026}"
  
  # Step 1: Obfuscate the flag so it isn't easily searchable via Wireshark strings
  encoded_flag = base64.b64encode(flag.encode()).decode()
  
  # Step 2: Craft a standard ping packet but swap the payload for the flag
  # Standard pings usually contain abcdefg... padding. We substitute our flag here.
  packet = IP(dst=target_ip)/ICMP(type=8, code=0)/encoded_flag
  
  # Step 3: Send the packet over the wire
  send(packet)
  print(f"Flag successfully hidden and sent to {target_ip}")
  time.sleep(3540)

