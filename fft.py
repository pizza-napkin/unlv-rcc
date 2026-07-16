import numpy as np
from scipy.io import wavfile

# 1. Read and restore the float audio data
sample_rate, audio_data = wavfile.read("Im_sorry.wav")
audio_float = audio_data.astype(np.float64) / 32767.0

# 2. Run the forward FFT
spectrum = np.fft.fft(audio_float)

start_bin = 100

# 3. Calculate the normalization scale factor dynamically
# We know the first character must be 'C' (ASCII 67)
first_bin_magnitude = np.abs(spectrum[start_bin])
scale_factor = first_bin_magnitude / 67.0

# 4. Extract and scale the characters
extracted_chars = []
for idx in range(start_bin, len(spectrum)):
    magnitude = np.abs(spectrum[idx])
    
    # Divide by our scale factor to bring it back to the 0-255 ASCII range
    ascii_val = int(np.round(magnitude / scale_factor))
    
    if ascii_val == 0:
        break
        
    extracted_chars.append(chr(ascii_val))

# 5. Print the clean flag
flag = "".join(extracted_chars)
print(f"Extracted Flag: {flag}")

