import numpy as np
from scipy.io import wavfile

# 1. Setup parameters
sample_rate = 44100
duration = 2.0
num_samples = int(sample_rate * duration)

# 2. Define the flag and convert to ASCII
flag = "CTF{fourier}"
ascii_values = [ord(char) for char in flag]

# 3. Create a blank spectrum (zeros)
spectrum = np.zeros(num_samples, dtype=complex)

# 4. Inject the flag into specific frequency bins
# We start at bin 100 to avoid low-frequency distortion
start_bin = 100
for i, val in enumerate(ascii_values):
    idx = start_bin + i
    # Inject real value into the positive frequency
    spectrum[idx] = val + 0j
    # Force conjugate symmetry: spectrum[N - idx] = conjugate(spectrum[idx])
    spectrum[num_samples - idx] = val - 0j

# 5. Transform to time domain (Audio)
audio_signal = np.fft.ifft(spectrum)

# 6. Keep only the real part and normalize
audio_real = np.real(audio_signal)
audio_real = audio_real / np.max(np.abs(audio_real))

# 7. Save as 16-bit PCM WAV file
audio_int16 = (audio_real * 32767).astype(np.int16)
wavfile.write("Im_sorry.wav", sample_rate, audio_int16)
print("CTF audio challenge 'Im_sorry.wav' generated!")

