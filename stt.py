import pyaudio
import wave
import numpy as np
import webrtcvad
import whisper
import collections
import time

model = whisper.load_model("base")  # or "tiny"/"small" for faster

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK_DURATION_MS = 30  # 30ms
CHUNK = int(RATE * CHUNK_DURATION_MS / 1000)
RECORD_TIMEOUT = 2  # seconds of silence before stopping
WAVE_OUTPUT_FILENAME = "audio.wav"

vad = webrtcvad.Vad()
vad.set_mode(2)  # 0: least aggressive, 3: most aggressive

def rms(data):
    """Compute RMS (Root Mean Square) energy of the audio chunk."""
    samples = np.frombuffer(data, dtype=np.int16)
    return np.sqrt(np.mean(samples**2))

def record_until_silence(ENERGY_THRESHOLD=800):
    audio = pyaudio.PyAudio()
    stream = audio.open(format=FORMAT, channels=CHANNELS,
                        rate=RATE, input=True, frames_per_buffer=CHUNK)

    print("🎙️ Ready and listening for voice...")
    frames = []
    ring_buffer = collections.deque(maxlen=int(RATE / CHUNK * RECORD_TIMEOUT))
    triggered = False
    start_time = time.time()

    try:
        while True:
            data = stream.read(CHUNK)
            volume = rms(data)

            if volume < ENERGY_THRESHOLD:
                is_speech = False
            else:
                is_speech = vad.is_speech(data, RATE)

            if not triggered:
                ring_buffer.append(data)
                if is_speech:
                    print("🗣️ Speech detected. Recording...")
                    triggered = True
                    frames.extend(ring_buffer)
                    ring_buffer.clear()
            else:
                frames.append(data)
                if not is_speech:
                    ring_buffer.append(data)
                    if time.time() - start_time > RECORD_TIMEOUT:
                        print("⏹️ Silence detected. Stopping recording.")
                        break
                else:
                    ring_buffer.clear()
                    start_time = time.time()
    except KeyboardInterrupt:
        pass
    finally:
        stream.stop_stream()
        stream.close()
        audio.terminate()

    # Save to WAV file
    wf = wave.open(WAVE_OUTPUT_FILENAME, 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(audio.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames))
    wf.close()

def transcribe_audio():
    result = model.transcribe(WAVE_OUTPUT_FILENAME)
    print("📝 Transcription:", result["text"])
    return result["text"]

def STT():

        record_until_silence()
        text = transcribe_audio()
        return text
        # Send to Groq or n8n
        # requests.post(N8N_WEBHOOK_URL, json={"text": text})


