# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2025 (C) Jeremy Fix
# Released under a Creative Commons
#
# -----------------------------------------------------------------------------

# Standard imports
import logging
import glob
import shutil
import os
import sys

# External imports
import librosa
import numpy as np
import matplotlib
matplotlib.use('tkagg')
import matplotlib.pyplot as plt
import scipy.signal as signal
import soundfile
from scipy.signal import wiener
import scipy.fft
from scipy.fft import rfft, rfftfreq
from scipy.signal import ShortTimeFFT
import librosa.display



def visualize_signals_temporal():

    logging.info("Visualizing signals in the temporal domain with librosa and matplotlib")
    for animal, filename in [
        ("sines", "sines/3_sines.ogg"),
        ("sines", "sines/4_sines.ogg"),
        ("cat", "cat/1-34094-B-5.ogg"),
        ("cow", "cow/1-16568-A-3.ogg"),
        ("crow", "crow/1-56233-A-9.ogg"),
        ("dog", "dog/2-114280-A-0.ogg"),
        ("frog", "frog/1-17970-A-4.ogg"),
        ("hen", "hen/1-31251-A-6.ogg"),
        ("insects", "insects/1-73585-A-7.ogg"),
        ("pig", "pig/1-260640-B-2.ogg"),
        ("rooster", "rooster/2-100786-A-1.ogg"),
        ("sheep", "sheep/2-119161-C-8.ogg"),
    ]:
        # TODO: To be implemented !
        # 1. Read a signal using librosa

        y, sampling_rate = librosa.load(filename)

        fig, ax = plt.subplots(nrows=1, ncols=1, sharex=True)
        img = librosa.display.waveshow(y, sr=sampling_rate)
        
        # 2. Visualize a signal using mapltolitbt
        #librosa.display.waveshow(y, sr=sampling_rate)
        plt.figure()
        plt.show()


def visualize_signals_spectral():
    logging.info("Visualization of the signals in the spectral domain with the FT")
    for animal, filename in [
        ("sines", "3_sines.ogg"),
        ("sines", "4_sines.ogg"),
    ]:
        y, sampling_rate = librosa.load(f"{animal}/{filename}", sr=None)
        print(
            f"Loaded a {animal} signal with {len(y)} datapoints, at sampling rate {sampling_rate} Hz"
        )
        print(len(y))
        t_indices = np.arange(len(y)) / sampling_rate
        # TODO: To be implemented !
        # 1. Compute the 2D Fourier Transform of the signal
        TFD = scipy.fft.rfft(y, n = len(y),axis= -1, norm="ortho")
        x = rfftfreq(len(y))
        # 2. Visualize the 2D Fourier Transform using matplotlib
        amplitude = np.log10(np.abs(TFD))
        plt.plot(x, amplitude)
        plt.figure()
        plt.show()


def compress_signal():
    """ 
    Compress a signal by zeroing a fraction of the frequency components in 
    the Fourier domain
    """

    frac_zeroed = 0.99
        
    for animal, filename in [
        ("cat", "1-34094-B-5.ogg"),
        ("cow", "1-16568-A-3.ogg")
    ]:

        # Load the sound
        y, sr = librosa.load(f"animals/{animal}/{filename}", sr=None)

        # Compute the fft
        D = scipy.fft.rfft(y)
        amplitude = np.log10(np.abs(D))


        # Compute and sort the magnitudes in order
        # to determine the amplitude threshold for zeroing
        # frac_zeroed components
        # To be implemented !
        amplitude_sorted = np.sort(amplitude)
        amplitude95 = amplitude_sorted[int(0.95*len(amplitude_sorted)):]
            
        # Compute the inverse fft
        y_compressed = scipy.fft.irfft(amplitude95)

        # Now we can write the file
        soundfile.write(f"compressed-{filename}", y_compressed, sr, compression_level=0.0)

def visualize_signals_stft():

    logging.info("Visualization of the signals in the spectral domain using the STFT")
    for animal, filename in [
    
        ("sines", "4_sines.ogg"),
        ("cat", "1-34094-B-5.ogg"),
        ("cow", "1-16568-A-3.ogg"),
        ("crow", "1-56233-A-9.ogg"),
        ("dog", "2-114280-A-0.ogg"),
        ("frog", "1-17970-A-4.ogg"),
        ("hen", "1-31251-A-6.ogg"),
        ("insects", "1-73585-A-7.ogg"),
        ("pig", "1-260640-B-2.ogg"),
        ("rooster", "2-100786-A-1.ogg"),
        ("sheep", "2-119161-C-8.ogg"),
    ]:
        y, sampling_rate = librosa.load(f"animals/{animal}/{filename}", sr=None)
        print(
            f"Loaded a {animal} signal with {len(y)} datapoints, at sampling rate {sampling_rate} Hz"
        )
        # TODO: To be implemented !


        T = 5
        f0 = 2048
        delta_f = 4096
        def sinus(t):
            return np.sin(np.pi*2*(f0+delta_f*t/T)*t)


        fe = 44100  # Fréquence d'échantillonnage en Hz (1000 échantillons/seconde)
        duree = 2.0  # Durée du signal en secondes
        N = int(duree * fe)  # Nombre total d'échantillons (2000 points)# Création du vecteur temps (de 0 à 1.999 s, avec un pas exact de 0.001 s)
        t = np.linspace(0, duree, N, endpoint=False)
        Y = sinus(t)
        
        
        
        #sampling_rate = fe
        # 1. Compute the Short Time Fourier Transform of the signal
        window=scipy.signal.get_window("hann", 2048, True)
        SFT = scipy.signal.ShortTimeFFT(window, 512, sampling_rate, fft_mode='onesided',mfft=None, dual_win=None, scale_to='magnitude')
        # 2. Visualize the transform using matplotlib in the time/frequency domain
        min_db = -80
        max_db = 0
        stft_matrix = SFT.stft(y)

        # 2. Visualize the transform using matplotlib in the time/frequency domain
        # Conversion de l'amplitude en décibels (dB)
        magnitude = np.abs(stft_matrix)
        signal_db = 20 * np.log10(magnitude)

        min_db = -80
        max_db = 0
        signal_clip = np.clip(signal_db, min_db, max_db)
        

        # Affichage du spectrogramme avec les bons axes (Temps et Fréquence)
        plt.figure()
        img = librosa.display.specshow(
            signal_clip,
            x_axis="time",
            y_axis="linear",
            sr=sampling_rate,
            
        )
        plt.title("Spectrogram")
        plt.colorbar(img, format="%+2.f dB")
        plt.tight_layout()
        plt.ylim(0,10000)
        plt.savefig("spectrogram.png")
        plt.show()

def compute_spectro(y, sampling_rate, hop_length, frame):
        #sampling_rate = fe
        # 1. Compute the Short Time Fourier Transform of the signal
        window=scipy.signal.get_window("hann", frame, True)
        SFT = scipy.signal.ShortTimeFFT(window, 512, sampling_rate, fft_mode='onesided',mfft=None, dual_win=None, scale_to='magnitude')
        # 2. Visualize the transform using matplotlib in the time/frequency domain
        min_db = -80
        max_db = 0
        stft_matrix = SFT.stft(y)

        # 2. Visualize the transform using matplotlib in the time/frequency domain
        # Conversion de l'amplitude en décibels (dB)
        magnitude = np.abs(stft_matrix)
        signal_db = 20 * np.log10(magnitude)

        min_db = -80
        max_db = 0
        signal_clip = np.clip(signal_db, min_db, max_db)
        
        # Affichage du spectrogramme avec les bons axes (Temps et Fréquence)
        
        return signal_clip
        
        



def filter_env_noises():
    """
    Filter the environmental noises with a Wiener filter
    and observe its influence in the spectral domain
    """

    for filename in glob.glob(f"animals/dog/*.ogg"):

        # Load the signal
        y, sr = librosa.load(filename, sr=None)
        
        # Filter the signal using a wiener filter

        y_filtered = scipy.signal.wiener(y, mysize =(4*2048,), noise=None)

        # Save both the file and the filtered sounds
        soundfile.write("filtered_orig.ogg", y, sr)
        soundfile.write("filtered.ogg", y_filtered, sr)

        # Visualisation
        hop_length = 2048 // 4
        S_orig_db = compute_spectro(y, sr, hop_length=hop_length)

        # Compute the STFT and convert to dB
        S_db_filtered = compute_spectro(y_filtered, sr, hop_length=hop_length)

        # Compute the average power of the signal and the filtered signal
        power_orig = np.mean(y**2)
        power_filtered = np.mean(y_filtered**2)
        logging.info(
            f"Attenuation : {power_filtered/power_orig * 100} {power_orig}"
        )

        # Visualize the results
        plt.figure()
        plt.subplot(2, 1, 1)
        librosa.display.specshow(S_orig_db, y_axis="log", sr=sr, hop_length=hop_length, x_axis="time" )
        plt.title("Original signal")
        plt.colorbar(format="%+2.f dB")

        plt.subplot(2, 1, 2)
        librosa.display.specshow(S_db_filtered, y_axis="log", sr=sr, x_axis="time")
        plt.title("Filtered signal")
        plt.colorbar(format="%+2.f dB")
        plt.tight_layout()
        plt.savefig(f"images/{filename.split('/')[-1]}_filtered.png")
        plt.show()
        plt.close("all")
        


def chunk_signal(y, sr, threshold=0.05):
    """
    Chunk a signal based on silent periods.
    """

    # Step 1 : Apply a wiener filter to remove the background noise
    # TODO: To be implemented !
    y_filtered = scipy.signal.wiener(y, mysize =(4*2048,), noise=None)
    
    # Step 2 : Compute the energy of the signal using a sliding window
    # TODO: To be implemented !
    frame_length = 1024
    hop_length = 512
    

    # Compute the average power of the signal and the filtered signal
   
    energy = librosa.feature.rms(None, y_filtered, frame_length, hop_length )

    # Step 3 : Detect silent periods based on the energy
    # TODO: To be implemented !
    # silent_frames is a numpy array of the same size as the input signal
    # where the silent frames are marked as True

    
    silent_frames = energy
    condition = (energy > 0.01)

    silent_frames[condition] = False
    silent_frames[~condition] = True

    # Step 4 : Chunk the signal with the consecutive non silent frames
    # Chunk the signal based on silent frames
    # and save them as separate files

    # First, we remove consecutive numbers from the silent_frames
    silent_frames_diff = (
        np.diff(silent_frames) > 1
    )  # array of size len(silent_frames) - 1
    # silent_frames_diff[i] is True if silent_frames[i+1] - silent_frames[i] > 1

    chunks = []
    if len(silent_frames) > 0:
        if silent_frames[0] > 0:
            chunk = y[0 : silent_frames[0] * hop_length]
            chunks.append(chunk)
        for idx, (is_start, frame_idx) in enumerate(
            zip(silent_frames_diff, silent_frames[:-1])
        ):
            if is_start:
                # We have a chunk
                start = frame_idx * hop_length
                stop = silent_frames[idx + 1] * hop_length
                chunks.append(y[start:stop])
    return chunks


def detect_silent():
    """
    Detect the silent periods in the animals signals for chunking
    the signal. Animals like dogs/crows often repeat their calls.

    Silent periods are defined as periods where the signal power is below a certain threshold.
    """
    logging.info("Testing silent periods detection in animal signals")

    for animal in ["dog", "crow"]:
        for filename in glob.glob(f"animals/{animal}/*.ogg"):

            # Load the signal
            y, sr = librosa.load(filename)

            # Filter the signal with a Wiener filter to remove
            # background noise
            # To Be implemented
            y = None

            # Compute the short-term energy of the signal
            # To Be implemented using the librosa.feature.rms
            energy = None
            frame_length = 1024
            hop_length = 512

            # Define a threshold for silence (e.g., 0.01)
            # And locate the time indices considered as silent
            threshold = 0.01
            silent_frames = None
            logging.info(f"Silent frames in {filename}: {silent_frames}")

            # Visualize the energy and silent frames
            plt.figure(figsize=(10, 4))
            plt.plot(energy[0], label="Short-term Energy")
            plt.axhline(
                y=threshold, color="r", linestyle="--", label="Silence Threshold"
            )
            plt.scatter(
                silent_frames,
                energy[0][silent_frames],
                color="red",
                label="Silent Frames",
            )
            plt.title(f"Silent Periods Detection in {filename}")
            plt.xlabel("Frame Index")
            plt.ylabel("Energy")
            plt.legend()
            plt.tight_layout()

            basename = filename.split("/")[-1].split(".")[0]
            plt.savefig(f"silents/{animal}_{basename}_silent_detection.png")

            # Chunk the signal based on silent frames
            # and save them as separate files
            # This is a bit tricky from an algorithmic point of view
            # take the time to think about your implementation
            


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # Part 1
    #visualize_signals_temporal()
    
    #visualize_signals_spectral()
    #visualize_signals_stft()
    #compress_signal()

    # Part 2 : filtering noise with Wiener
    #filter_env_noises()

    # Part 3 : Chunking and detecting silent periods
    # detect_silent()

