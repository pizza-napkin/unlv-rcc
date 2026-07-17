import zipfile

# 1. Create a baseline archive with both a decoy and the secret flag
with zipfile.ZipFile('base.zip', 'w', compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr('decoy.txt', 'This is just a harmless text file.')
    z.writestr('flag.txt', 'CTF{local_header_hidden}')

with open('base.zip', 'rb') as f:
    archive_bytes = bytearray(f.read())

# 2. Locate the start of the Central Directory (PK\x01\x02)
first_cd_idx = archive_bytes.find(b'PK\x01\x02')

if first_cd_idx != -1:
    # 3. Locate the flag's entry within the Central Directory
    flag_cd_idx = archive_bytes.find(b'PK\x01\x02', first_cd_idx + 4)
    
    if flag_cd_idx != -1:
        # 4. Locate where the flag's entry ends in the Central Directory
        end_of_flag_cd = archive_bytes.find(b'PK\x01\x02', flag_cd_idx + 4)
        if end_of_flag_cd == -1:
            # If it's the last file, find the End of Central Directory record (PK\x05\x06)
            end_of_flag_cd = archive_bytes.find(b'PK\x05\x06', flag_cd_idx)
            
        # FIX: Splicing correctly using end_of_flag_cd
        manipulated_bytes = archive_bytes[:flag_cd_idx] + archive_bytes[end_of_flag_cd:]

        # 5. Correct the End of Central Directory (EOCD) totals
        eocd_idx = manipulated_bytes.find(b'PK\x05\x06')
        if eocd_idx != -1:
            # Decrease 'Total number of central directory records on this disk' (offset 8)
            manipulated_bytes[eocd_idx + 8] = 1 
            # Decrease 'Total number of central directory records' (offset 10)
            manipulated_bytes[eocd_idx + 10] = 1 
            
            # Recalculate and update the size of the Central Directory (offset 12)
            new_cd_size = eocd_idx - first_cd_idx
            manipulated_bytes[eocd_idx + 12:eocd_idx + 16] = new_cd_size.to_bytes(4, byteorder='little')

        # Save the hardened archive
        with open('hardened_secret.zip', 'wb') as f:
            f.write(manipulated_bytes)

