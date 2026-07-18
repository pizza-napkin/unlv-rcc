import subprocess
import sys

def encode_to_zero_width(flag, visible_prefix="if theres an error in this code ", visible_suffix=" restart your terminal"):
    # Convert each character of the flag to an 8-bit binary string
    binary_str = "".join(format(ord(char), "08b") for char in flag)
    
    # Map '0' to Zero-Width Space and '1' to Zero-Width Non-Joiner
    zwc_str = ""
    for bit in binary_str:
        if bit == "0":
            zwc_str += "\u200b"
        elif bit == "1":
            zwc_str += "\u200c"
            
    # Combine everything into the final stego string
    full_payload = f'{visible_prefix}{zwc_str}{visible_suffix}'
    return full_payload

def copy_to_clipboard(text):
    # Cross-platform clipboard utility compatibility check
    try:
        if sys.platform == "win32":
            subprocess.run("clip", input=text, text=True, check=True)
        elif sys.platform == "darwin":
            subprocess.run("pbcopy", input=text, text=True, check=True)
        else: # Linux (requires xclip)
            subprocess.run(["xclip", "-selection", "clipboard"], input=text, text=True, check=True)
        print("Success! The hidden flag payload has been copied to your clipboard.")
    except Exception as e:
        print(f"Could not autocopy to clipboard automatically: {e}")
        print("Manually copy the line between the brackets below:")
        print(f"[{text}]")

# Your CTF flag to hide
flag_to_hide = "FLAG{ZWC_exec}"

# Generate and copy
payload = encode_to_zero_width(flag_to_hide)
copy_to_clipboard(payload)

