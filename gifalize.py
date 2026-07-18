def embed_gif_application_block(input_gif_path, output_gif_path, flag_str):
    # Read the original image bytes
    with open(input_gif_path, 'rb') as f:
        gif_data = bytearray(f.read())
    
    # Verify the file ends with the standard GIF trailer byte (0x3B)
    if gif_data[-1] != 0x3B:
        raise ValueError("Invalid GIF or missing trailing indicator.")
        
    # Convert text payload to raw bytes
    payload_bytes = flag_str.encode('utf-8')
    payload_len = len(payload_bytes)
    
    if payload_len > 255:
        raise ValueError("This basic block example handles flags up to 255 bytes.")

    # Assemble the explicit Application Extension header
    # 0x21, 0xFF, 0x0B -> Introducer, Application Label, Header Size (11 bytes)
    # 'STBOX89a' -> Custom 8-byte Application Identifier
    # '001' -> Custom 3-byte Authentication Code
    header = b'\x21\xFF\x0B' + b'STBOX89a' + b'001'
    
    # Assemble the payload data sub-block
    # [Length Byte] + [Payload Bytes] + [Block Terminator (0x00)]
    data_sub_block = bytes([payload_len]) + payload_bytes + b'\x00'
    
    # Combine the structures
    custom_segment = header + data_sub_block
    
    # Inject directly prior to the closing trailer byte
    modified_gif = gif_data[:-1] + custom_segment + b'\x3B'
    
    # Output the modified asset
    with open(output_gif_path, 'wb') as f:
        f.write(modified_gif)
    print(f"Successfully embedded flag into application segment. Saved to: {output_gif_path}")

# Example Usage
embed_gif_application_block("sea.gif", "sea_lion.gif", "FLAG{ext_app_seg}")


