import pyaudio
import numpy as np
import threading
import time
import winsound

class AudioDetector:
    def __init__(self):
        self.CHUNK = 1024
        self.FORMAT = pyaudio.paInt16
        self.CHANNELS = 1
        self.RATE = 44100
        self.THRESHOLD = 4000  # Adjust based on environment
        self.last_log_time = 0
        
        self.p = pyaudio.PyAudio()
        self.stream = None
        self.running = False
        self.suspicious = False
        self.thread = None

    def start(self):
        if self.running:
            return
            
        self.running = True
        self.stream = self.p.open(format=self.FORMAT,
                                channels=self.CHANNELS,
                                rate=self.RATE,
                                input=True,
                                frames_per_buffer=self.CHUNK)
        
        self.thread = threading.Thread(target=self._listen)
        self.thread.daemon = True
        self.thread.start()
        print("Audio detection started.")

    def _listen(self):
        while self.running:
            try:
                data = self.stream.read(self.CHUNK, exception_on_overflow=False)
                audio_data = np.frombuffer(data, dtype=np.int16)

                # Check for loud noise
                if np.max(np.abs(audio_data)) > self.THRESHOLD:
                    if not self.suspicious:
                        current_time = time.time()
                        if current_time - self.last_log_time > 1:  # 1 second cooldown
                            print("Suspicious audio detected!")
                            self.last_log_time = current_time
                        self.suspicious = True
                        # Optional: Beep here or let main loop handle it
                        # winsound.Beep(2500, 1000) 
                else:
                    self.suspicious = False
                    
            except Exception as e:
                print(f"Audio detection error: {e}")
                time.sleep(0.1)

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join()
        
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        
        self.p.terminate()
        print("Audio detection stopped.")

    def is_suspicious(self):
        return self.suspicious
