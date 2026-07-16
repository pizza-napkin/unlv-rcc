from scapy.all import sniff, ICMP, IP
import base64

def process_packet(packet):
    # Check if the packet has an ICMP layer and is an Echo Request (type 8)
    if packet.haslayer(ICMP) and packet[ICMP].type == 8:
        # Extract the raw payload data
        raw_payload = packet[ICMP].load
        
        try:
            # Step 1: Try decoding the payload from Base64
            decoded_bytes = base64.b64decode(raw_payload)
            decoded_str = decoded_bytes.decode('utf-8')
            
            # Step 2: Check if it contains the known CTF flag format
            if "CTF{" in decoded_str:
                print(f"[+] Flag Found: {decoded_str}")
        except Exception:
            # Skip normal packets that don't conform to Base64 format
            pass

print("Sniffing for hidden ICMP flags...")
sniff(filter="icmp", prn=process_packet, store=0)

