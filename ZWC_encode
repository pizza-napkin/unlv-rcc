def decode_zero_width(hidden_text):
    # Map the hidden Unicode characters back to binary strings
    binary_str = ""
    for char in hidden_text:
        if char == "\u200b":    # Zero-Width Space
            binary_str += "0"
        elif char == "\u200c":  # Zero-Width Non-Joiner
            binary_str += "1"
        elif char == " ":       # Skip visible spaces if used as delimiters
            continue

    # Ensure we have binary data to decode
    if not binary_str:
        return "No zero-width hidden data found."

    # Split the binary string into 8-bit blocks (bytes) and convert to text
    flag = ""
    for i in range(0, len(binary_str), 8):
        byte = binary_str[i:i+8]
        if len(byte) == 8:
            flag += chr(int(byte, 2))
            
    return flag

# Example usage: Paste the raw string containing the hidden data here
# Note: The hidden characters are embedded between the quotes below
stego_text = str(input("? "))

extracted_flag = decode_zero_width(stego_text)
print(f"Extracted Flag: {extracted_flag}")
