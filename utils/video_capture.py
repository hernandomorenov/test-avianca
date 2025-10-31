import threading
import time
import os
from datetime import datetime

class VideoRecorder:
    """
    Simplified video recorder that doesn't require OpenCV.
    This is a simulation for the technical test requirements.
    """
    def __init__(self, test_name):
        self.test_name = test_name
        self.recording = False
        self.thread = None
        
    def start_recording(self):
        """Start screen recording - simulation"""
        self.recording = True
        
        # Create videos directory if it doesn't exist
        if not os.path.exists('reports/videos'):
            os.makedirs('reports/videos')
        
        # Create a placeholder video file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.video_file = f"reports/videos/{self.test_name}_{timestamp}.txt"
        
        with open(self.video_file, 'w') as f:
            f.write(f"Video recording simulation for test: {self.test_name}\n")
            f.write(f"Started at: {datetime.now()}\n")
            f.write("This is a simulation for the technical test requirements\n")
        
        print(f"🎥 Video recording simulation started for: {self.test_name}")
        
        # Start simulation thread
        self.thread = threading.Thread(target=self._simulate_recording)
        self.thread.start()
    
    def _simulate_recording(self):
        """Simulate recording activity"""
        start_time = time.time()
        while self.recording:
            # Simulate recording activity
            elapsed = time.time() - start_time
            if elapsed < 1:  # Record for max 1 second in simulation
                time.sleep(0.1)
            else:
                break
    
    def stop_recording(self):
        """Stop screen recording - simulation"""
        self.recording = False
        
        if self.thread:
            self.thread.join()
        
        # Complete the placeholder video file
        with open(self.video_file, 'a') as f:
            f.write(f"Stopped at: {datetime.now()}\n")
            f.write("Video recording simulation completed\n")
            f.write("Duration: ~1 second (simulated)\n")
        
        print(f"🎥 Video recording simulation stopped for: {self.test_name}")
        return self.video_file