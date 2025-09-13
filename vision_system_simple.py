#!/usr/bin/env python3
"""
Simplified Vision System for Beru AI
Basic computer vision capabilities using only OpenCV
"""

import cv2
import numpy as np
import os
import json
import time
from datetime import datetime
from typing import List, Dict, Tuple, Optional

class SimpleVisionSystem:
    """Simplified vision system using only OpenCV"""
    
    def __init__(self):
        """Initialize simplified vision system"""
        self.camera = None
        self.is_active = False
        self.visual_memory = []
        
        # Basic OpenCV face detection (built-in, no external dependencies)
        self.face_cascade = None
        try:
            # Try to load OpenCV's built-in face detection
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            if os.path.exists(cascade_path):
                self.face_cascade = cv2.CascadeClassifier(cascade_path)
                print("✅ Face detection cascade loaded")
            else:
                print("⚠️ Face detection cascade not found")
        except Exception as e:
            print(f"⚠️ Face detection initialization error: {e}")
            
        print("👁️ Simple Vision System initialized")
        
    def start_camera(self, camera_index: int = 0):
        """Start camera capture"""
        try:
            self.camera = cv2.VideoCapture(camera_index)
            if not self.camera.isOpened():
                print("❌ Could not open camera")
                return False
                
            self.is_active = True
            print("📹 Camera started successfully")
            return True
            
        except Exception as e:
            print(f"❌ Camera error: {e}")
            return False
            
    def stop_camera(self):
        """Stop camera capture"""
        if self.camera:
            self.camera.release()
        self.is_active = False
        print("📹 Camera stopped")
        
    def capture_frame(self) -> Optional[np.ndarray]:
        """Capture a single frame from camera"""
        if not self.camera or not self.is_active:
            return None
            
        ret, frame = self.camera.read()
        if ret:
            return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return None
        
    def detect_faces_simple(self, frame: np.ndarray) -> List[Dict]:
        """Detect faces using OpenCV's built-in cascade classifier"""
        faces = []
        
        if self.face_cascade is None:
            return faces
            
        try:
            # Convert to grayscale for face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
            
            # Detect faces
            face_rects = self.face_cascade.detectMultiScale(
                gray, 
                scaleFactor=1.1, 
                minNeighbors=5, 
                minSize=(30, 30)
            )
            
            for (x, y, w, h) in face_rects:
                face_info = {
                    'bbox': (x, y, w, h),
                    'confidence': 0.8,  # Default confidence for cascade
                    'type': 'face'
                }
                faces.append(face_info)
                
        except Exception as e:
            print(f"❌ Face detection error: {e}")
            
        return faces
        
    def detect_objects_simple(self, frame: np.ndarray) -> List[Dict]:
        """Detect basic objects using contour detection"""
        try:
            # Convert to grayscale
            gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
            
            # Apply Gaussian blur to reduce noise
            blurred = cv2.GaussianBlur(gray, (5, 5), 0)
            
            # Edge detection
            edges = cv2.Canny(blurred, 50, 150)
            
            # Find contours
            contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            objects = []
            for contour in contours:
                # Filter small contours
                area = cv2.contourArea(contour)
                if area > 1000:  # Minimum area threshold
                    x, y, w, h = cv2.boundingRect(contour)
                    
                    object_info = {
                        'bbox': (x, y, w, h),
                        'area': area,
                        'type': 'object'
                    }
                    
                    # Simple shape classification
                    if w > 0 and h > 0:
                        aspect_ratio = w / h
                        if 0.8 < aspect_ratio < 1.2:
                            object_info['shape'] = 'square'
                        elif aspect_ratio > 2:
                            object_info['shape'] = 'horizontal'
                        elif aspect_ratio < 0.5:
                            object_info['shape'] = 'vertical'
                        else:
                            object_info['shape'] = 'rectangle'
                            
                    objects.append(object_info)
                    
            return objects
            
        except Exception as e:
            print(f"❌ Object detection error: {e}")
            return []
            
    def analyze_scene_simple(self, frame: np.ndarray) -> Dict:
        """Analyze the scene using basic computer vision"""
        try:
            analysis = {
                'timestamp': datetime.now().isoformat(),
                'faces_detected': 0,
                'objects_detected': 0,
                'brightness': 0,
                'contrast': 0,
                'dominant_colors': []
            }
            
            # Detect faces
            faces = self.detect_faces_simple(frame)
            analysis['faces_detected'] = len(faces)
            
            # Detect objects
            objects = self.detect_objects_simple(frame)
            analysis['objects_detected'] = len(objects)
            
            # Analyze brightness and contrast
            gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
            analysis['brightness'] = float(np.mean(gray))
            analysis['contrast'] = float(np.std(gray))
            
            # Find dominant colors (simplified)
            try:
                # Resize frame for faster processing
                small_frame = cv2.resize(frame, (50, 50))
                pixels = small_frame.reshape(-1, 3)
                
                # Simple color clustering
                from sklearn.cluster import KMeans
                kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
                kmeans.fit(pixels)
                colors = kmeans.cluster_centers_
                analysis['dominant_colors'] = colors.tolist()
            except Exception as e:
                print(f"⚠️ Color analysis error: {e}")
                analysis['dominant_colors'] = []
                
            # Store in visual memory
            self.visual_memory.append(analysis)
            
            # Keep only recent memories
            if len(self.visual_memory) > 50:
                self.visual_memory = self.visual_memory[-50:]
                
            return analysis
            
        except Exception as e:
            print(f"❌ Scene analysis error: {e}")
            return {}
            
    def get_visual_summary(self) -> str:
        """Get a summary of what the system has seen"""
        if not self.visual_memory:
            return "I haven't seen anything yet."
            
        recent_analysis = self.visual_memory[-1]
        
        summary = f"I can see {recent_analysis['faces_detected']} faces"
        summary += f" and {recent_analysis['objects_detected']} objects."
        
        if recent_analysis['brightness'] > 150:
            summary += " The scene is well-lit."
        elif recent_analysis['brightness'] < 100:
            summary += " The scene is dimly lit."
            
        return summary
        
    def get_camera_status(self) -> Dict:
        """Get camera status information"""
        status = {
            'is_active': self.is_active,
            'camera_available': self.camera is not None,
            'face_detection_available': self.face_cascade is not None,
            'visual_memories': len(self.visual_memory)
        }
        
        if self.camera:
            status['resolution'] = (
                int(self.camera.get(cv2.CAP_PROP_FRAME_WIDTH)),
                int(self.camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
            )
            status['fps'] = self.camera.get(cv2.CAP_PROP_FPS)
            
        return status
        
    def take_photo(self, filename: str = None) -> Optional[str]:
        """Take a photo and save it"""
        try:
            frame = self.capture_frame()
            if frame is None:
                return None
                
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"photo_{timestamp}.jpg"
                
            # Save photo to OneDrive Pictures folder
            onedrive_path = r"C:\Users\jithi\OneDrive\Pictures\ai bero images and video"
            
            # Create directory if it doesn't exist
            os.makedirs(onedrive_path, exist_ok=True)
            
            # Full file path
            full_path = os.path.join(onedrive_path, filename)
                
            # Convert back to BGR for saving
            bgr_frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            cv2.imwrite(full_path, bgr_frame)
            
            print(f"📸 Photo saved as {filename} in OneDrive folder")
            return filename
            
        except Exception as e:
            print(f"❌ Photo capture error: {e}")
            return None
            
    def start_video_recording(self, filename: str = None, duration: int = 10) -> Optional[str]:
        """Start recording video for specified duration"""
        try:
            if not self.is_active:
                if not self.start_camera():
                    return None
                    
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"video_{timestamp}.mp4"
                
            # Save video to OneDrive Pictures folder
            onedrive_path = r"C:\Users\jithi\OneDrive\Pictures\ai bero images and video"
            
            # Create directory if it doesn't exist
            os.makedirs(onedrive_path, exist_ok=True)
            
            # Full file path
            full_path = os.path.join(onedrive_path, filename)
                
            # Get camera properties for video writer
            fps = int(self.camera.get(cv2.CAP_PROP_FPS))
            if fps == 0:
                fps = 30  # Default FPS if camera doesn't provide it
                
            width = int(self.camera.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            # Create video writer
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            video_writer = cv2.VideoWriter(full_path, fourcc, fps, (width, height))
            
            if not video_writer.isOpened():
                print("❌ Could not create video writer")
                return None
                
            print(f"🎥 Starting video recording for {duration} seconds...")
            print(f"📹 Recording to: {filename}")
            
            # Record frames for specified duration
            start_time = time.time()
            frame_count = 0
            
            while time.time() - start_time < duration:
                frame = self.capture_frame()
                if frame is not None:
                    # Convert RGB to BGR for video writer
                    bgr_frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                    video_writer.write(bgr_frame)
                    frame_count += 1
                    
                # Small delay to maintain frame rate
                time.sleep(1/fps)
                
            # Release video writer
            video_writer.release()
            
            print(f"✅ Video recording completed: {frame_count} frames saved to {filename} in OneDrive folder")
            return filename
            
        except Exception as e:
            print(f"❌ Video recording error: {e}")
            return None
            
    def record_video_with_audio(self, filename: str = None, duration: int = 10) -> Optional[str]:
        """Record video with audio (if available)"""
        try:
            if not self.is_active:
                if not self.start_camera():
                    return None
                    
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"video_audio_{timestamp}.mp4"
                
            # Save video to OneDrive Pictures folder
            onedrive_path = r"C:\Users\jithi\OneDrive\Pictures\ai bero images and video"
            
            # Create directory if it doesn't exist
            os.makedirs(onedrive_path, exist_ok=True)
                
            print(f"🎥 Starting video+audio recording for {duration} seconds...")
            print(f"📹 Recording to: {filename} in OneDrive folder")
            
            # For now, use basic video recording
            # Audio recording would require additional audio libraries
            result = self.start_video_recording(filename, duration)
            
            if result:
                print("💡 Note: Audio recording requires additional setup")
                
            return result
            
        except Exception as e:
            print(f"❌ Video+audio recording error: {e}")
            return None
