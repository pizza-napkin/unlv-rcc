import eyed3

def hide_ctf_flag_in_mp3(audio_path, output_path, flag_str):
    """Loads an MP3, adds a custom hidden frame with the flag, and saves it."""
    # 1. Load the audio file
    audio_file = eyed3.load(audio_path)
    
    if audio_file is None:
        raise FileNotFoundError(f"Could not load file at {audio_path}")
    
    # Initialize the ID3 tag structure if the file lacks one
    if audio_file.tag is None:
        audio_file.initTag()
    
    # 2. Inject the flag into a custom User Text Frame (TXXX)
    # Misleading description label to trick basic inspection
    custom_key = "ENC_ENGINE_VER" 
    
    audio_file.tag.user_text_frames.set(flag_str, description=custom_key)
    
    # 3. Save the modified audio data to the output file
    # eyeD3 modifies files in-place, so we copy or just save directly
    audio_file.tag.save(version=eyed3.id3.ID3_V2_4)
    print(f"[+] Cleanly embedded CTF flag under key '{custom_key}' into {audio_path}!")

# Example execution:
hide_ctf_flag_in_mp3("rick_roll.mp3", "challenge_audio.mp3", "CTF{1d3_v2_txxx_h1dd3n_m3t4d4t4}")


