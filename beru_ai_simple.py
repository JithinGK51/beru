#!/usr/bin/env python3
"""
Beru AI - Simplified Version
Core AI functionality without complex dependencies
"""

import os
import sys
import json
import time
import threading
from datetime import datetime
from typing import Dict, List, Any, Optional

# Try to import vision system
try:
    from vision_system_simple import SimpleVisionSystem
    VISION_AVAILABLE = True
except ImportError:
    VISION_AVAILABLE = False
    print("⚠️ Vision system not available")

# Try to import brain system
try:
    from brain_system import BrainSystem
    BRAIN_AVAILABLE = True
except ImportError:
    BRAIN_AVAILABLE = False
    print("⚠️ Brain system not available")

# Try to import system automation
try:
    from system_automation import SystemAutomation
    AUTOMATION_AVAILABLE = True
except ImportError:
    AUTOMATION_AVAILABLE = False
    print("⚠️ System automation not available")

# Try to import GUI components
try:
    import customtkinter as ctk
    GUI_AVAILABLE = True
except ImportError:
    GUI_AVAILABLE = False
    print("⚠️ GUI not available")

# Try to import speech components
try:
    import pyttsx3
    SPEECH_AVAILABLE = True
except ImportError:
    SPEECH_AVAILABLE = False
    print("⚠️ Speech synthesis not available")

try:
    import speech_recognition as sr
    RECOGNITION_AVAILABLE = True
except ImportError:
    RECOGNITION_AVAILABLE = False
    print("⚠️ Speech recognition not available")

class BeruAISimple:
    """Simplified Beru AI with core functionality"""
    
    def __init__(self):
        """Initialize simplified Beru AI"""
        self.name = "Beru AI"
        self.version = "2.0.0"
        self.is_active = False
        self.is_listening = False
        
        # Initialize components
        self.vision_system = None
        self.brain_system = None
        self.system_automation = None
        self.speech_engine = None
        self.recognizer = None
        self.gui = None
        
        # Conversation history
        self.conversation_history = []
        
        # Initialize systems
        self._initialize_systems()
        
    def _initialize_systems(self):
        """Initialize available systems"""
        print(f"🤖 Initializing {self.name} v{self.version}...")
        
        # Initialize vision system
        if VISION_AVAILABLE:
            try:
                self.vision_system = SimpleVisionSystem()
                print("✅ Vision system initialized")
            except Exception as e:
                print(f"❌ Vision system error: {e}")
                
        # Initialize brain system
        if BRAIN_AVAILABLE:
            try:
                self.brain_system = BrainSystem()
                print("✅ Brain system initialized")
            except Exception as e:
                print(f"❌ Brain system error: {e}")
                
        # Initialize system automation
        if AUTOMATION_AVAILABLE:
            try:
                self.system_automation = SystemAutomation()
                print("✅ System automation initialized")
            except Exception as e:
                print(f"❌ System automation error: {e}")
                
        # Initialize speech synthesis
        if SPEECH_AVAILABLE:
            try:
                self.speech_engine = pyttsx3.init()
                voices = self.speech_engine.getProperty('voices')
                
                # Try to set male voice
                male_voice = None
                for voice in voices:
                    if "male" in voice.name.lower() or "david" in voice.name.lower():
                        male_voice = voice
                        break
                        
                if male_voice:
                    self.speech_engine.setProperty('voice', male_voice.id)
                    
                self.speech_engine.setProperty('rate', 180)
                self.speech_engine.setProperty('volume', 0.9)
                print("✅ Speech synthesis initialized")
            except Exception as e:
                print(f"❌ Speech synthesis error: {e}")
                
        # Initialize speech recognition
        if RECOGNITION_AVAILABLE:
            try:
                self.recognizer = sr.Recognizer()
                self.recognizer.energy_threshold = 4000
                self.recognizer.dynamic_energy_threshold = True
                print("✅ Speech recognition initialized")
            except Exception as e:
                print(f"❌ Speech recognition error: {e}")
                
        # Initialize GUI
        if GUI_AVAILABLE:
            try:
                self._init_gui()
                print("✅ GUI initialized")
            except Exception as e:
                print(f"❌ GUI error: {e}")
                
        print(f"🎯 {self.name} initialization complete!")
        
    def _init_gui(self):
        """Initialize simplified GUI"""
        try:
            ctk.set_appearance_mode("dark")
            ctk.set_default_color_theme("blue")
            
            self.gui = ctk.CTk()
            self.gui.title(f"{self.name} - Simplified")
            self.gui.geometry("500x400")
            self.gui.resizable(True, True)
            
            self._create_gui_elements()
            
            # Start network monitoring
            self._start_network_monitoring()
            
        except Exception as e:
            print(f"❌ GUI initialization error: {e}")
            self.gui = None
            
    def _create_gui_elements(self):
        """Create GUI elements"""
        if not self.gui:
            return
            
        # Main frame
        main_frame = ctk.CTkFrame(self.gui)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title_label = ctk.CTkLabel(
            main_frame, 
            text=f"{self.name} - Simplified Version", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.pack(pady=15)
        
        # Status frame
        status_frame = ctk.CTkFrame(main_frame)
        status_frame.pack(fill="x", padx=20, pady=8)
        
        self.status_label = ctk.CTkLabel(
            status_frame, 
            text="Status: Ready", 
            font=ctk.CTkFont(size=14)
        )
        self.status_label.pack(pady=8)
        
        # Control buttons
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", padx=20, pady=8)
        
        self.listen_button = ctk.CTkButton(
            button_frame,
            text="Start Listening",
            command=self.start_listening,
            font=ctk.CTkFont(size=14)
        )
        self.listen_button.pack(side="left", padx=10, pady=8)
        
        self.stop_button = ctk.CTkButton(
            button_frame,
            text="Stop Listening",
            command=self.stop_listening,
            font=ctk.CTkFont(size=14),
            state="disabled"
        )
        self.stop_button.pack(side="left", padx=10, pady=8)
        
        # Voice commands info
        info_frame = ctk.CTkFrame(main_frame)
        info_frame.pack(fill="x", padx=20, pady=8)
        
        ctk.CTkLabel(
            info_frame, 
            text="Voice Commands:", 
            font=ctk.CTkFont(size=12, weight="bold")
        ).pack(pady=3)
        
        commands_text = "• 'Take photo' - Capture image\n• 'Screenshot' - Capture screen\n• 'Record video' - Record video (5s default)\n• 'Record video for X seconds' - Custom duration\n• 'Shutdown/Restart/Sleep' - System power control\n• 'Cancel shutdown/restart' - Abort pending actions\n• 'System status' - Show info\n• 'Open/Close [app]' - Control apps\n• 'Learn [command] means [response]' - Teach new command\n• 'Improve response for [command] to [response]' - Better responses\n• 'Show learning stats' - View learning progress\n• 'Search commands for [query]' - Find learned commands\n• 'Network status' - Show connection info\n• 'Test speed' - Check network speed\n• 'Network speed' - Current speeds"
        
        commands_label = ctk.CTkLabel(
            info_frame,
            text=commands_text,
            font=ctk.CTkFont(size=11),
            justify="left"
        )
        commands_label.pack(pady=5)
        
        # Network monitoring section
        network_frame = ctk.CTkFrame(main_frame)
        network_frame.pack(fill="x", padx=20, pady=8)
        
        ctk.CTkLabel(
            network_frame, 
            text="🌐 Network Monitor", 
            font=ctk.CTkFont(size=12, weight="bold")
        ).pack(pady=3)
        
        # Network status labels
        self.network_status_label = ctk.CTkLabel(
            network_frame,
            text="Status: Checking...",
            font=ctk.CTkFont(size=11)
        )
        self.network_status_label.pack(pady=2)
        
        self.download_speed_label = ctk.CTkLabel(
            network_frame,
            text="📥 Download: --",
            font=ctk.CTkFont(size=11)
        )
        self.download_speed_label.pack(pady=2)
        
        self.upload_speed_label = ctk.CTkLabel(
            network_frame,
            text="📤 Upload: --",
            font=ctk.CTkFont(size=11)
        )
        self.upload_speed_label.pack(pady=2)
        
        self.ping_label = ctk.CTkLabel(
            network_frame,
            text="🏓 Ping: --",
            font=ctk.CTkFont(size=11)
        )
        self.ping_label.pack(pady=2)
        
        # Network control buttons
        network_button_frame = ctk.CTkFrame(network_frame)
        network_button_frame.pack(fill="x", padx=10, pady=5)
        
        self.refresh_network_button = ctk.CTkButton(
            network_button_frame,
            text="Refresh Network",
            command=self._refresh_network_display,
            font=ctk.CTkFont(size=10),
            height=25
        )
        self.refresh_network_button.pack(side="left", padx=5, pady=3)
        
        self.speed_test_button = ctk.CTkButton(
            network_button_frame,
            text="Speed Test",
            command=self._run_speed_test_gui,
            font=ctk.CTkFont(size=10),
            height=25
        )
        self.speed_test_button.pack(side="left", padx=5, pady=3)
        
        # Conversation display
        conv_frame = ctk.CTkFrame(main_frame)
        conv_frame.pack(fill="both", expand=True, padx=20, pady=8)
        
        ctk.CTkLabel(
            conv_frame, 
            text="Conversation:", 
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(anchor="w", padx=10, pady=3)
        
        self.conversation_text = ctk.CTkTextbox(
            conv_frame,
            font=ctk.CTkFont(size=12),
            wrap="word"
        )
        self.conversation_text.pack(fill="both", expand=True, padx=10, pady=3)
        
    def speak(self, text: str):
        """Make Beru speak with emphasis and clarity"""
        if not SPEECH_AVAILABLE or not self.speech_engine:
            print(f"🔊 Beru: {text}")
            return
            
        try:
            # Set speech properties for better clarity and emphasis
            self.speech_engine.setProperty('rate', 140)  # Slightly slower rate for clarity
            self.speech_engine.setProperty('volume', 0.95)  # Very high volume for emphasis
            
            # Speak the text with emphasis
            self.speech_engine.say(text)
            self.speech_engine.runAndWait()
            
            # Log the spoken text
            self._log_conversation("Beru", text)
            
        except Exception as e:
            print(f"❌ Speech error: {e}")
            print(f"🔊 Beru: {text}")
            
    def _speak_completion_message(self, text: str):
        """Speak completion messages with extra emphasis and clarity"""
        if not SPEECH_AVAILABLE or not self.speech_engine:
            print(f"🔊 COMPLETION: {text}")
            return
            
        try:
            print(f"🎤 Setting speech properties...")
            # Set speech properties for maximum clarity and emphasis
            self.speech_engine.setProperty('rate', 130)  # Even slower for emphasis
            self.speech_engine.setProperty('volume', 1.0)  # Maximum volume
            
            # Add emphasis to the message
            emphasized_text = f"COMMAND COMPLETED! {text}"
            print(f"🎤 Speaking: {emphasized_text}")
            
            # Speak the emphasized text
            self.speech_engine.say(emphasized_text)
            self.speech_engine.runAndWait()
            
            # Log the emphasized completion message
            self._log_conversation("Beru", emphasized_text)
            print(f"🎤 Completion message spoken successfully!")
            
        except Exception as e:
            print(f"❌ Completion speech error: {e}")
            print(f"🔊 COMPLETION: {text}")
            
    def listen(self) -> str:
        """Listen for voice input"""
        if not RECOGNITION_AVAILABLE or not self.recognizer:
            return "speech_not_available"
            
        try:
            with sr.Microphone() as source:
                print("🎤 Listening...")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                
            text = self.recognizer.recognize_google(audio)
            print(f"👤 User said: {text}")
            self._log_conversation("User", text)
            return text
            
        except sr.WaitTimeoutError:
            return "timeout"
        except sr.UnknownValueError:
            return "unclear"
        except Exception as e:
            print(f"❌ Listening error: {e}")
            return "error"
            
    def process_input(self, user_input: str) -> str:
        """Process user input and generate response"""
        try:
            # Store the last user input for context in cancel commands
            self._last_user_input = user_input
            
            input_lower = user_input.lower()
            
            # Basic command recognition
            if "hello" in input_lower or "hi" in input_lower:
                return "Hello! I'm Beru, your AI assistant. How can I help you today?"
                
            elif "how are you" in input_lower:
                return "I'm functioning well, thank you for asking! I'm ready to assist you."
                
            elif "open" in input_lower:
                return self._handle_open_command(user_input)
                
            elif "close" in input_lower:
                return self._handle_close_command(user_input)
                
            elif "take photo" in input_lower or "photo" in input_lower or "capture photo" in input_lower:
                return self._handle_photo_command()
                
            elif "screenshot" in input_lower or "take screenshot" in input_lower:
                return self._handle_screenshot_command()
                
            elif "record video" in input_lower or "video recording" in input_lower:
                return self._handle_video_recording_command(user_input)
                
            elif "shutdown" in input_lower or "turn off" in input_lower or "power off" in input_lower:
                return self._handle_shutdown_command(user_input)
                
            elif "restart" in input_lower or "reboot" in input_lower:
                return self._handle_restart_command(user_input)
                
            elif "sleep" in input_lower or "suspend" in input_lower:
                return self._handle_sleep_command()
                
            elif "hibernate" in input_lower:
                return self._handle_hibernate_command()
                
            elif "cancel" in input_lower and ("shutdown" in input_lower or "restart" in input_lower or "sleep" in input_lower):
                return self._handle_cancel_command()
                
            elif "what can you do" in input_lower:
                return "I can talk, listen, take photos, take screenshots, record videos, control system power (shutdown, restart, sleep), open and close applications, learn new commands, improve responses, monitor network speed and status, and help you with various tasks. What would you like me to do?"
                
            elif "vision" in input_lower or "see" in input_lower:
                return self._handle_vision_command(user_input)
                
            elif "network" in input_lower or "internet" in input_lower:
                return self._handle_network_command(user_input)
                
            else:
                # Use brain system if available
                if BRAIN_AVAILABLE and self.brain_system:
                    try:
                        result = self.brain_system.process_input(user_input)
                        return result.get('response', "I'm still learning. Could you please rephrase that?")
                    except Exception as e:
                        print(f"❌ Brain processing error: {e}")
                        
                return "That's an interesting point. I'm still learning and would love to hear more about what you think."
                
        except Exception as e:
            print(f"❌ Processing error: {e}")
            return "I'm sorry, I encountered an error processing your request."
            
    def _handle_open_command(self, user_input: str) -> str:
        """Handle opening applications"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            return "I'm sorry, I can't open applications right now."
            
        try:
            words = user_input.lower().split()
            if "open" in words:
                app_index = words.index("open") + 1
                if app_index < len(words):
                    app_name = words[app_index]
                    result = self.system_automation.open_application(app_name)
                    return result.get('message', f"Attempted to open {app_name}")
                    
            return "Please specify what application you'd like me to open."
            
        except Exception as e:
            return f"I encountered an error while trying to open the application: {str(e)}"
            
    def _handle_close_command(self, user_input: str) -> str:
        """Handle closing applications"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            return "I'm sorry, I can't close applications right now."
            
        try:
            words = user_input.lower().split()
            if "close" in words:
                app_index = words.index("close") + 1
                if app_index < len(words):
                    app_name = words[app_index]
                    result = self.system_automation.close_application(app_name)
                    return result.get('message', f"Attempted to close {app_name}")
                    
            return "Please specify what application you'd like me to close."
            
        except Exception as e:
            return f"I encountered an error while trying to close the application: {str(e)}"
            
    def _handle_photo_command(self) -> str:
        """Handle photo command"""
        if not VISION_AVAILABLE or not self.vision_system:
            error_msg = "I'm sorry, I can't take photos right now."
            self._notify_command_completion("Photo Capture", error_msg, success=False)
            return error_msg
            
        try:
            if not self.vision_system.is_active:
                self.vision_system.start_camera()
                
            filename = self.vision_system.take_photo()
            if filename:
                result_msg = f"Photo saved as {filename}"
                self._notify_command_completion("Photo Capture", result_msg, success=True)
                return f"I've taken a photo and saved it as {filename}"
            else:
                error_msg = "I'm sorry, I couldn't take a photo right now."
                self._notify_command_completion("Photo Capture", error_msg, success=False)
                return error_msg
                
        except Exception as e:
            error_msg = f"I encountered an error while taking a photo: {str(e)}"
            self._notify_command_completion("Photo Capture", error_msg, success=False)
            return error_msg
            
    def _handle_screenshot_command(self) -> str:
        """Handle screenshot command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            error_msg = "I'm sorry, I can't take screenshots right now."
            self._notify_command_completion("Screenshot", error_msg, success=False)
            return error_msg
            
        try:
            result = self.system_automation.perform_system_action('screenshot')
            if result.get('success', False):
                result_msg = result.get('message', 'Screenshot taken successfully')
                self._notify_command_completion("Screenshot", result_msg, success=True)
                return result_msg
            else:
                error_msg = "I'm sorry, I couldn't take a screenshot right now."
                self._notify_command_completion("Screenshot", error_msg, success=False)
                return error_msg
                
        except Exception as e:
            error_msg = f"I encountered an error while taking a screenshot: {str(e)}"
            self._notify_command_completion("Screenshot", error_msg, success=False)
            return error_msg
            
    def _handle_video_recording_command(self, user_input: str) -> str:
        """Handle video recording command"""
        if not VISION_AVAILABLE or not self.vision_system:
            error_msg = "I'm sorry, I can't record videos right now."
            self._notify_command_completion("Video Recording", error_msg, success=False)
            return error_msg
            
        try:
            if not self.vision_system.is_active:
                self.vision_system.start_camera()
                
            # Parse duration from user input
            duration = 5  # Default duration in seconds
            
            input_lower = user_input.lower()
            
            # Look for duration patterns
            if "for" in input_lower:
                parts = input_lower.split("for")
                if len(parts) > 1:
                    duration_text = parts[1].strip()
                    
                    # Extract numbers and units
                    import re
                    numbers = re.findall(r'\d+', duration_text)
                    if numbers:
                        duration = int(numbers[0])
                        
                        # Check for time units
                        if "minute" in duration_text or "min" in duration_text:
                            duration *= 60
                        elif "second" in duration_text or "sec" in duration_text:
                            pass  # Already in seconds
                            
                        # Limit duration to reasonable bounds
                        if duration > 300:  # 5 minutes max
                            duration = 300
                            return f"I'll record a video for 5 minutes (maximum allowed). Starting recording..."
                        elif duration < 1:
                            duration = 1
                            
            # Start recording
            print(f"🎥 Starting video recording for {duration} seconds...")
            filename = self.vision_system.start_video_recording(duration=duration)
            
            if filename:
                if duration >= 60:
                    duration_str = f"{duration//60}m {duration%60}s"
                else:
                    duration_str = f"{duration}s"
                    
                result_msg = f"Video recorded for {duration_str} and saved as {filename}"
                self._notify_command_completion("Video Recording", result_msg, success=True)
                return f"I've recorded a {duration_str} video and saved it as {filename}"
            else:
                error_msg = "I'm sorry, I couldn't record a video right now."
                self._notify_command_completion("Video Recording", error_msg, success=False)
                return error_msg
                
        except Exception as e:
            print(f"❌ Video recording error: {e}")
            error_msg = f"I encountered an error while recording a video: {str(e)}"
            self._notify_command_completion("Video Recording", error_msg, success=False)
            return error_msg
            
    def _handle_shutdown_command(self, user_input: str) -> str:
        """Handle system shutdown command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            error_msg = "I'm sorry, I can't shutdown the system right now."
            self._notify_command_completion("System Shutdown", error_msg, success=False)
            return error_msg
            
        try:
            input_lower = user_input.lower()
            force = "force" in input_lower or "immediately" in input_lower or "now" in input_lower
            
            if force:
                self.speak("Warning! Force shutting down the system immediately.")
                result = self.system_automation.shutdown_system(force=True)
            else:
                self.speak("Initiating system shutdown. You can cancel by saying 'cancel shutdown'.")
                result = self.system_automation.shutdown_system(force=False)
                
            if result.get('success', False):
                result_msg = result.get('message', 'Shutdown initiated')
                self._notify_command_completion("System Shutdown", result_msg, success=True)
                return result_msg
            else:
                error_msg = f"Failed to shutdown: {result.get('message', 'Unknown error')}"
                self._notify_command_completion("System Shutdown", error_msg, success=False)
                return error_msg
                
        except Exception as e:
            error_msg = f"I encountered an error while trying to shutdown: {str(e)}"
            self._notify_command_completion("System Shutdown", error_msg, success=False)
            return error_msg
            
    def _handle_restart_command(self, user_input: str) -> str:
        """Handle system restart command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            error_msg = "I'm sorry, I can't restart the system right now."
            self._notify_command_completion("System Restart", error_msg, success=False)
            return error_msg
            
        try:
            input_lower = user_input.lower()
            force = "force" in input_lower or "immediately" in input_lower or "now" in input_lower
            
            if force:
                self.speak("Warning! Force restarting the system immediately.")
                result = self.system_automation.restart_system(force=True)
            else:
                self.speak("Initiating system restart. You can cancel by saying 'cancel restart'.")
                result = self.system_automation.restart_system(force=False)
                
            if result.get('success', False):
                result_msg = result.get('message', 'Restart initiated')
                self._notify_command_completion("System Restart", result_msg, success=True)
                return result_msg
            else:
                error_msg = f"Failed to restart: {result.get('message', 'Unknown error')}"
                self._notify_command_completion("System Restart", error_msg, success=False)
                return error_msg
                
        except Exception as e:
            error_msg = f"I encountered an error while trying to restart: {str(e)}"
            self._notify_command_completion("System Restart", error_msg, success=False)
            return error_msg
            
    def _handle_sleep_command(self) -> str:
        """Handle system sleep command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            error_msg = "I'm sorry, I can't put the system to sleep right now."
            self._notify_command_completion("System Sleep", error_msg, success=False)
            return error_msg
            
        try:
            self.speak("Putting the system to sleep.")
            result = self.system_automation.sleep_system()
            
            if result.get('success', False):
                result_msg = result.get('message', 'System is going to sleep')
                self._notify_command_completion("System Sleep", result_msg, success=True)
                return result_msg
            else:
                error_msg = f"Failed to sleep: {result.get('message', 'Unknown error')}"
                self._notify_command_completion("System Sleep", error_msg, success=False)
                return error_msg
                
        except Exception as e:
            error_msg = f"I encountered an error while trying to sleep: {str(e)}"
            self._notify_command_completion("System Sleep", error_msg, success=False)
            return error_msg
            
    def _handle_hibernate_command(self) -> str:
        """Handle system hibernate command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            error_msg = "I'm sorry, I can't hibernate the system right now."
            self._notify_command_completion("System Hibernate", error_msg, success=False)
            return error_msg
            
        try:
            self.speak("Hibernating the system.")
            result = self.system_automation.hibernate_system()
            
            if result.get('success', False):
                result_msg = result.get('message', 'System is hibernating')
                self._notify_command_completion("System Hibernate", result_msg, success=True)
                return result_msg
            else:
                error_msg = f"Failed to hibernate: {result.get('message', 'Unknown error')}"
                self._notify_command_completion("System Hibernate", error_msg, success=False)
                return error_msg
                
        except Exception as e:
            error_msg = f"I encountered an error while trying to hibernate: {str(e)}"
            self._notify_command_completion("System Hibernate", error_msg, success=False)
            return error_msg
            
    def _handle_cancel_command(self) -> str:
        """Handle cancel system action command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            error_msg = "I'm sorry, I can't cancel system actions right now."
            self._notify_command_completion("System Action Cancel", error_msg, success=False)
            return error_msg
            
        try:
            # Check if user specified what to cancel
            user_input = getattr(self, '_last_user_input', '').lower()
            
            if 'shutdown' in user_input or 'turn off' in user_input:
                self.speak("Cancelling shutdown.")
                result = self.system_automation.cancel_shutdown()
                command_type = "Shutdown Cancel"
            elif 'restart' in user_input or 'reboot' in user_input:
                self.speak("Cancelling restart.")
                result = self.system_automation.cancel_restart()
                command_type = "Restart Cancel"
            elif 'sleep' in user_input or 'hibernate' in user_input:
                self.speak("Cancelling sleep.")
                result = self.system_automation.cancel_sleep()
                command_type = "Sleep Cancel"
            else:
                # General cancel for any pending system action
                self.speak("Cancelling system action.")
                result = self.system_automation.cancel_system_action()
                command_type = "System Action Cancel"
            
            if result.get('success', False):
                result_msg = result.get('message', 'System action cancelled')
                self._notify_command_completion(command_type, result_msg, success=True)
                return result_msg
            else:
                error_msg = f"Failed to cancel: {result.get('message', 'Unknown error')}"
                self._notify_command_completion(command_type, error_msg, success=False)
                return error_msg
                
        except Exception as e:
            error_msg = f"I encountered an error while trying to cancel: {str(e)}"
            self._notify_command_completion("System Action Cancel", error_msg, success=False)
            return error_msg
            
    def _handle_learning_command(self, user_input: str) -> str:
        """Handle learning/teaching commands"""
        if not BRAIN_AVAILABLE or not self.brain_system:
            error_msg = "I'm sorry, I can't learn new commands right now."
            self._notify_command_completion("Command Learning", error_msg, success=False)
            return error_msg
            
        try:
            # Parse learning command
            input_lower = user_input.lower()
            
            if "learn" in input_lower:
                # Format: "learn [command] means [response]"
                if "means" in input_lower:
                    parts = input_lower.split("means")
                    if len(parts) == 2:
                        command = parts[0].replace("learn", "").strip()
                        response = parts[1].strip()
                        
                        if command and response:
                            result = self.brain_system.learn_command(command, response)
                            if result.get('success', False):
                                result_msg = f"I've learned that '{command}' means '{response}'. I'll remember this for next time!"
                                self._notify_command_completion("Command Learning", result_msg, success=True)
                                return f"✅ {result_msg}"
                            else:
                                error_msg = f"Failed to learn: {result.get('message', 'Unknown error')}"
                                self._notify_command_completion("Command Learning", error_msg, success=False)
                                return f"❌ {error_msg}"
                        else:
                            error_msg = "Please specify both the command and what it means. For example: 'learn hello means greeting'"
                            self._notify_command_completion("Command Learning", error_msg, success=False)
                            return error_msg
                    else:
                        error_msg = "Please use the format: 'learn [command] means [response]'"
                        self._notify_command_completion("Command Learning", error_msg, success=False)
                        return error_msg
                else:
                    error_msg = "Please use the format: 'learn [command] means [response]'"
                    self._notify_command_completion("Command Learning", error_msg, success=False)
                    return error_msg
                    
            elif "teach" in input_lower:
                # Format: "teach me [command] is [response]"
                if "is" in input_lower:
                    parts = input_lower.split("is")
                    if len(parts) == 2:
                        command = parts[0].replace("teach me", "").strip()
                        response = parts[1].strip()
                        
                        if command and response:
                            result = self.brain_system.learn_command(command, response)
                            if result.get('success', False):
                                result_msg = f"Thank you for teaching me! I now know that '{command}' is '{response}'."
                                self._notify_command_completion("Command Learning", result_msg, success=True)
                                return f"✅ {result_msg}"
                            else:
                                error_msg = f"Failed to learn: {result.get('message', 'Unknown error')}"
                                self._notify_command_completion("Command Learning", error_msg, success=False)
                                return f"❌ {error_msg}"
                        else:
                            error_msg = "Please specify both the command and what it is. For example: 'teach me hello is greeting'"
                            self._notify_command_completion("Command Learning", error_msg, success=False)
                            return error_msg
                    else:
                        error_msg = "Please use the format: 'teach me [command] is [response]'"
                        self._notify_command_completion("Command Learning", error_msg, success=False)
                        return error_msg
                else:
                    error_msg = "Please use the format: 'teach me [command] is [response]'"
                    self._notify_command_completion("Command Learning", error_msg, success=False)
                    return error_msg
            
            error_msg = "I'm not sure how to learn from that. Please use 'learn [command] means [response]' or 'teach me [command] is [response]'"
            self._notify_command_completion("Command Learning", error_msg, success=False)
            return error_msg
            
        except Exception as e:
            error_msg = f"I encountered an error while learning: {str(e)}"
            self._notify_command_completion("Command Learning", error_msg, success=False)
            return error_msg
            
    def _handle_improve_response_command(self, user_input: str) -> str:
        """Handle improve response commands"""
        if not BRAIN_AVAILABLE or not self.brain_system:
            return "I'm sorry, I can't improve responses right now."
            
        try:
            # Format: "improve response for [command] to [new_response]"
            input_lower = user_input.lower()
            
            if "for" in input_lower and "to" in input_lower:
                parts = input_lower.split("for")
                if len(parts) > 1:
                    command_part = parts[1].split("to")
                    if len(command_part) == 2:
                        command = command_part[0].strip()
                        new_response = command_part[1].strip()
                        
                        if command and new_response:
                            result = self.brain_system.improve_response(command, new_response)
                            if result.get('success', False):
                                return f"✅ I've improved my response for '{command}' from '{result.get('old_response')}' to '{new_response}'."
                            else:
                                return f"❌ Failed to improve response: {result.get('message', 'Unknown error')}"
                        else:
                            return "Please specify both the command and the new response. For example: 'improve response for hello to hi there'"
                    else:
                        return "Please use the format: 'improve response for [command] to [new_response]'"
                else:
                    return "Please use the format: 'improve response for [command] to [new_response]'"
            else:
                return "Please use the format: 'improve response for [command] to [new_response]'"
                
        except Exception as e:
            return f"I encountered an error while improving the response: {str(e)}"
            
    def _handle_forget_command(self, user_input: str) -> str:
        """Handle forget command requests"""
        if not BRAIN_AVAILABLE or not self.brain_system:
            return "I'm sorry, I can't forget commands right now."
            
        try:
            # Format: "forget command [command_name]"
            input_lower = user_input.lower()
            
            if "command" in input_lower:
                command = input_lower.replace("forget command", "").strip()
                
                if command:
                    result = self.brain_system.forget_command(command)
                    if result.get('success', False):
                        return f"✅ I've forgotten the command '{command}'. I won't use it anymore."
                    else:
                        return f"❌ Failed to forget command: {result.get('message', 'Unknown error')}"
                else:
                    return "Please specify which command to forget. For example: 'forget command hello'"
            else:
                return "Please use the format: 'forget command [command_name]'"
                
        except Exception as e:
            return f"I encountered an error while forgetting the command: {str(e)}"
            
    def _handle_show_learning_command(self) -> str:
        """Handle show learning stats command"""
        if not BRAIN_AVAILABLE or not self.brain_system:
            return "I'm sorry, I can't show learning stats right now."
            
        try:
            stats = self.brain_system.get_learning_stats()
            
            if stats.get('success', False):
                total_commands = stats.get('total_commands', 0)
                total_usage = stats.get('total_usage', 0)
                avg_confidence = stats.get('average_confidence', 0)
                
                response = f"📚 Learning Statistics:\n"
                response += f"• Total Commands Learned: {total_commands}\n"
                response += f"• Total Usage: {total_usage}\n"
                response += f"• Average Confidence: {avg_confidence}\n"
                
                # Show most used commands
                most_used = stats.get('most_used_commands', [])
                if most_used:
                    response += f"\n🔥 Most Used Commands:\n"
                    for cmd in most_used[:3]:
                        response += f"• '{cmd['command']}' (used {cmd['usage_count']} times)\n"
                
                # Show recent commands
                recent = stats.get('recent_commands', [])
                if recent:
                    response += f"\n🕒 Recent Commands:\n"
                    for cmd in recent[:3]:
                        response += f"• '{cmd['command']}' (confidence: {cmd['confidence']})\n"
                
                return response
            else:
                return f"❌ Failed to get learning stats: {stats.get('message', 'Unknown error')}"
                
        except Exception as e:
            return f"I encountered an error while getting learning stats: {str(e)}"
            
    def _handle_search_commands_command(self, user_input: str) -> str:
        """Handle search commands command"""
        if not BRAIN_AVAILABLE or not self.brain_system:
            return "I'm sorry, I can't search commands right now."
            
        try:
            # Format: "search commands for [query]"
            input_lower = user_input.lower()
            
            if "for" in input_lower:
                query = input_lower.split("for")[1].strip()
                
                if query:
                    results = self.brain_system.search_learned_commands(query)
                    
                    if results:
                        response = f"🔍 Search Results for '{query}':\n"
                        for i, result in enumerate(results[:5], 1):
                            response += f"{i}. '{result['command']}' → '{result['response']}' (score: {result['score']})\n"
                        return response
                    else:
                        return f"🔍 No commands found matching '{query}'"
                else:
                    return "Please specify what to search for. For example: 'search commands for photo'"
            else:
                return "Please use the format: 'search commands for [query]'"
                
        except Exception as e:
            return f"I encountered an error while searching commands: {str(e)}"
            
    def _handle_network_command(self, user_input: str) -> str:
        """Handle general network-related commands"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            return "I'm sorry, I can't check network information right now."
            
        try:
            input_lower = user_input.lower()
            
            if "speed" in input_lower:
                return self._handle_speed_test_command()
            elif "status" in input_lower:
                return self._handle_network_status_command()
            elif "connection" in input_lower:
                return self._handle_network_status_command()
            else:
                # Default to network status
                return self._handle_network_status_command()
                
        except Exception as e:
            return f"I encountered an error while checking network information: {str(e)}"
            
    def _handle_speed_test_command(self) -> str:
        """Handle network speed test command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            return "I'm sorry, I can't test network speed right now."
            
        try:
            self.speak("Testing your network speed. This will take a few seconds.")
            
            # Get real-time network stats first
            real_time_stats = self.system_automation.get_real_time_network_stats()
            
            # Perform comprehensive speed test
            speed_test = self.system_automation.test_network_speed()
            
            if speed_test.get('success', False) and real_time_stats.get('success', False):
                speed_results = speed_test['speed_results']
                rt_stats = real_time_stats
                
                # Format the response
                response = "🌐 Network Speed Test Results:\n\n"
                
                # Real-time speeds
                response += f"📥 Current Download: {rt_stats['download_speed']}\n"
                response += f"📤 Current Upload: {rt_stats['upload_speed']}\n"
                
                # Tested speeds
                if speed_results['download_speed'] > 0:
                    download_mbps = speed_results['download_speed'] / 1024  # Convert KB/s to MB/s
                    response += f"📥 Tested Download: {download_mbps:.1f} MB/s\n"
                    
                if speed_results['upload_speed'] > 0:
                    upload_mbps = speed_results['upload_speed'] / 1024  # Convert KB/s to MB/s
                    response += f"📤 Tested Upload: {upload_mbps:.1f} MB/s\n"
                    
                if speed_results['ping'] > 0:
                    response += f"🏓 Ping: {speed_results['ping']:.1f} ms\n"
                    
                # Speed rating
                if speed_results['download_speed'] > 0:
                    if download_mbps > 50:
                        rating = "🚀 Excellent"
                    elif download_mbps > 25:
                        rating = "✅ Good"
                    elif download_mbps > 10:
                        rating = "⚠️ Fair"
                    else:
                        rating = "🐌 Slow"
                    response += f"\n📊 Speed Rating: {rating}"
                    
                return response
            else:
                return "❌ Failed to test network speed. Please check your internet connection."
                
        except Exception as e:
            return f"I encountered an error while testing network speed: {str(e)}"
            
    def _handle_network_status_command(self) -> str:
        """Handle network status command"""
        if not AUTOMATION_AVAILABLE or not self.system_automation:
            return "I'm sorry, I can't check network status right now."
            
        try:
            # Get comprehensive network status
            network_status = self.system_automation.get_network_status()
            real_time_stats = self.system_automation.get_real_time_network_stats()
            
            if network_status.get('success', False) and real_time_stats.get('success', False):
                net_info = network_status['network_info']
                rt_stats = real_time_stats
                
                # Format the response
                response = "🌐 Network Status:\n\n"
                
                # Connection status
                if net_info['internet_connected']:
                    response += "✅ Internet: Connected\n"
                else:
                    response += "❌ Internet: Disconnected\n"
                    
                # Current speeds
                response += f"📥 Download: {rt_stats['download_speed']}\n"
                response += f"📤 Upload: {rt_stats['upload_speed']}\n"
                
                # Network interfaces
                if net_info['interfaces']:
                    response += f"\n🔌 Network Interfaces:\n"
                    for interface, info in net_info['interfaces'].items():
                        if 'ip' in info:
                            response += f"• {interface}: {info['ip']}\n"
                            
                # Connection stats
                response += f"\n📊 Connection Statistics:\n"
                response += f"• Active Connections: {net_info['active_connections']}\n"
                response += f"• Total Connections: {net_info['total_connections']}\n"
                response += f"• Data Sent: {self._format_bytes(net_info['bytes_sent'])}\n"
                response += f"• Data Received: {self._format_bytes(net_info['bytes_recv'])}\n"
                
                # Gateway info
                if 'default_gateway' in net_info and net_info['default_gateway'] != 'Unknown':
                    response += f"• Gateway: {net_info['default_gateway']}\n"
                    
                return response
            else:
                return "❌ Failed to get network status. Please check your connection."
                
        except Exception as e:
            return f"I encountered an error while checking network status: {str(e)}"
            
    def _format_bytes(self, bytes_value: int) -> str:
        """Format bytes to human-readable format"""
        if bytes_value < 1024:
            return f"{bytes_value} B"
        elif bytes_value < 1024 * 1024:
            return f"{bytes_value/1024:.1f} KB"
        elif bytes_value < 1024 * 1024 * 1024:
            return f"{bytes_value/(1024*1024):.1f} MB"
        else:
            return f"{bytes_value/(1024*1024*1024):.1f} GB"
            
    def _refresh_network_display(self):
        """Refresh network display in GUI"""
        try:
            if not AUTOMATION_AVAILABLE or not self.system_automation:
                return
                
            # Get real-time network stats
            real_time_stats = self.system_automation.get_real_time_network_stats()
            network_status = self.system_automation.get_network_status()
            
            if real_time_stats.get('success', False) and network_status.get('success', False):
                rt_stats = real_time_stats
                net_info = network_status['network_info']
                
                # Update status safely on main thread
                if net_info['internet_connected']:
                    self.gui.after(0, lambda: self.network_status_label.configure(text="Status: ✅ Connected"))
                else:
                    self.gui.after(0, lambda: self.network_status_label.configure(text="Status: ❌ Disconnected"))
                    
                # Update speeds safely on main thread
                self.gui.after(0, lambda: self.download_speed_label.configure(text=f"📥 Download: {rt_stats['download_speed']}"))
                self.gui.after(0, lambda: self.upload_speed_label.configure(text=f"📤 Upload: {rt_stats['upload_speed']}"))
                
                # Update ping safely on main thread
                speed_test = self.system_automation.test_network_speed()
                if speed_test.get('success', False) and speed_test['speed_results']['ping'] > 0:
                    ping_time = speed_test['speed_results']['ping']
                    self.gui.after(0, lambda: self.ping_label.configure(text=f"🏓 Ping: {ping_time:.1f} ms"))
                else:
                    self.gui.after(0, lambda: self.ping_label.configure(text="🏓 Ping: --"))
                    
        except Exception as e:
            print(f"❌ Error refreshing network display: {e}")
            
    def _run_speed_test_gui(self):
        """Run speed test from GUI button"""
        try:
            if not AUTOMATION_AVAILABLE or not self.system_automation:
                return
                
            # Disable button during test safely on main thread
            self.gui.after(0, lambda: self.speed_test_button.configure(state="disabled", text="Testing..."))
            
            # Run speed test in background
            def run_test():
                try:
                    result = self._handle_speed_test_command()
                    
                    # Update GUI with results
                    if hasattr(self, 'conversation_text'):
                        self.conversation_text.insert("end", f"\n[Network] {result}\n")
                        self.conversation_text.see("end")
                        
                    # Re-enable button safely on main thread
                    self.gui.after(0, lambda: self.speed_test_button.configure(state="normal", text="Speed Test"))
                    
                except Exception as e:
                    print(f"❌ Speed test error: {e}")
                    self.gui.after(0, lambda: self.speed_test_button.configure(state="normal", text="Speed Test"))
                    
            # Run in background thread
            import threading
            test_thread = threading.Thread(target=run_test, daemon=True)
            test_thread.start()
            
        except Exception as e:
            print(f"❌ Error running speed test: {e}")
            self.speed_test_button.configure(state="normal", text="Speed Test")
            
    def _start_network_monitoring(self):
        """Start continuous network monitoring"""
        try:
            if not AUTOMATION_AVAILABLE or not self.system_automation:
                return
                
            # Temporarily disable network monitoring to fix threading issues
            print("⚠️ Network monitoring temporarily disabled to fix threading issues")
            return
            
            # Start monitoring thread
            def monitor_network():
                while hasattr(self, 'gui') and self.gui:
                    try:
                        # Schedule GUI update on main thread
                        if self.gui:
                            self.gui.after(0, self._refresh_network_display)
                        time.sleep(5)  # Update every 5 seconds
                    except Exception as e:
                        print(f"❌ Network monitoring error: {e}")
                        time.sleep(10)  # Wait longer on error
                        
            import threading
            self.network_monitor_thread = threading.Thread(target=monitor_network, daemon=True)
            self.network_monitor_thread.start()
            
        except Exception as e:
            print(f"❌ Error starting network monitoring: {e}")
            
    def _handle_vision_command(self, user_input: str) -> str:
        """Handle vision-related commands"""
        if not VISION_AVAILABLE or not self.vision_system:
            return "I'm sorry, I can't see right now."
            
        try:
            if not self.vision_system.is_active:
                self.vision_system.start_camera()
                
            frame = self.vision_system.capture_frame()
            if frame is not None:
                analysis = self.vision_system.analyze_scene_simple(frame)
                return self.vision_system.get_visual_summary()
            else:
                return "I'm sorry, I can't see anything right now."
                
        except Exception as e:
            return f"I encountered an error while trying to see: {str(e)}"
            
    def _log_conversation(self, speaker: str, text: str):
        """Log conversation to GUI and history"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {speaker}: {text}\n"
        
        # Add to conversation history
        self.conversation_history.append((speaker, text, timestamp))
        
        # Update GUI if available
        if self.gui and hasattr(self, 'conversation_text'):
            try:
                self.conversation_text.insert("end", log_entry)
                self.conversation_text.see("end")
            except Exception as e:
                print(f"❌ GUI update error: {e}")
                
    def _notify_command_completion(self, command_type: str, result: str, success: bool = True):
        """Notify user that a command has been completed"""
        try:
            # Create completion message based on command type
            completion_message = self._generate_completion_message(command_type, result, success)
            
            print(f"🔔 Completion notification: {completion_message}")
            print(f"🔊 SPEECH_AVAILABLE: {SPEECH_AVAILABLE}")
            print(f"🔊 Speech engine: {self.speech_engine}")
            
            # ALWAYS speak the completion message loudly and clearly
            if SPEECH_AVAILABLE and self.speech_engine:
                print(f"🎯 Speaking completion message...")
                # Speak with extra emphasis and clear pronunciation
                self._speak_completion_message(completion_message)
                # Add a small pause to ensure message is heard
                time.sleep(0.5)
                print(f"✅ Completion message spoken successfully!")
            else:
                # If speech is not available, print loudly
                print(f"🔊 {completion_message}")
            
            # Log to conversation
            self._log_conversation("Beru", completion_message)
            
            # Update status in GUI
            if self.gui and hasattr(self, 'status_label'):
                try:
                    if success:
                        self.status_label.configure(text="Status: ✅ Command Completed")
                    else:
                        self.status_label.configure(text="Status: ❌ Command Failed")
                    
                    # Reset status after 3 seconds using main thread scheduling
                    import threading
                    def reset_status():
                        time.sleep(3)
                        if self.gui and hasattr(self, 'status_label'):
                            try:
                                self.gui.after(0, lambda: self.status_label.configure(text="Status: Ready"))
                            except Exception as e:
                                print(f"❌ Status reset error: {e}")
                    
                    reset_thread = threading.Thread(target=reset_status, daemon=True)
                    reset_thread.start()
                    
                except Exception as e:
                    print(f"❌ Status update error: {e}")
                    
        except Exception as e:
            print(f"❌ Completion notification error: {e}")
            
    def _generate_completion_message(self, command_type: str, result: str, success: bool) -> str:
        """Generate appropriate completion message based on command type"""
        if not success:
            return f"❌ {command_type} failed: {result}"
            
        # Generate success messages that are clear and conversational when spoken
        if command_type == "Photo Capture":
            return f"✅ Photo captured successfully! {result}"
        elif command_type == "Screenshot":
            return f"✅ Screenshot taken successfully! {result}"
        elif command_type == "Video Recording":
            return f"✅ Video recording completed! {result}"
        elif command_type == "Application Open":
            return f"✅ Application opened successfully! {result}"
        elif command_type == "Application Close":
            return f"✅ Application closed successfully! {result}"
        elif command_type == "System Shutdown":
            return f"✅ System shutdown initiated! {result}"
        elif command_type == "System Restart":
            return f"✅ System restart initiated! {result}"
        elif command_type == "System Sleep":
            return f"✅ System going to sleep! {result}"
        elif command_type == "System Hibernate":
            return f"✅ System hibernating! {result}"
        elif command_type == "System Action Cancel":
            return f"✅ System action cancelled! {result}"
        elif command_type == "Network Speed Test":
            return f"✅ Network speed test completed! {result}"
        elif command_type == "Network Status":
            return f"✅ Network status retrieved! {result}"
        elif command_type == "Command Learning":
            return f"✅ Command learned successfully! {result}"
        elif command_type == "Response Improvement":
            return f"✅ Response improved successfully! {result}"
        elif command_type == "Command Removal":
            return f"✅ Command removed successfully! {result}"
        elif command_type == "Learning Stats":
            return f"✅ Learning statistics displayed! {result}"
        elif command_type == "Command Search":
            return f"✅ Command search completed! {result}"
        elif command_type == "Vision Analysis":
            return f"✅ Vision analysis completed! {result}"
        else:
            return f"✅ {command_type} completed successfully! {result}"
            
    def start_listening(self):
        """Start listening for voice commands"""
        if not RECOGNITION_AVAILABLE:
            self.speak("Speech recognition is not available")
            return
            
        self.is_listening = True
        self.is_active = True
        
        if self.gui:
            self.status_label.configure(text="Status: Listening...")
            self.listen_button.configure(state="disabled")
            self.stop_button.configure(state="normal")
            
        print("🎤 Started listening...")
        
        # Start listening in background thread
        self.listening_thread = threading.Thread(target=self._listening_loop, daemon=True)
        self.listening_thread.start()
        
    def stop_listening(self):
        """Stop listening for voice commands"""
        self.is_listening = False
        
        if self.gui:
            self.status_label.configure(text="Status: Stopped")
            self.listen_button.configure(state="normal")
            self.stop_button.configure(state="disabled")
            
        print("🛑 Stopped listening")
        
    def _listening_loop(self):
        """Main listening loop"""
        while self.is_listening:
            try:
                user_input = self.listen()
                
                if user_input and user_input not in ["timeout", "unclear", "error", "speech_not_available"]:
                    # Process the input
                    response = self.process_input(user_input)
                    
                    # Speak the response
                    self.speak(response)
                    
                elif user_input == "speech_not_available":
                    print("⚠️ Speech recognition not available, stopping listening")
                    break
                    
            except Exception as e:
                print(f"❌ Listening loop error: {e}")
                time.sleep(1)
                
    def show_system_status(self):
        """Show system status (voice command)"""
        status_text = "System Status:\n"
        
        if VISION_AVAILABLE and self.vision_system:
            vision_status = self.vision_system.get_camera_status()
            status_text += f"Vision: {'Active' if vision_status['is_active'] else 'Inactive'}\n"
            
        if AUTOMATION_AVAILABLE and self.system_automation:
            try:
                system_status = self.system_automation.get_system_status()
                status_text += f"Running Apps: {system_status.get('running_apps_count', 0)}\n"
            except:
                status_text += "System: Available\n"
                
        if BRAIN_AVAILABLE and self.brain_system:
            status_text += "Brain: Active\n"
            
        status_text += f"Speech: {'Available' if SPEECH_AVAILABLE else 'Not Available'}\n"
        status_text += f"Recognition: {'Available' if RECOGNITION_AVAILABLE else 'Not Available'}"
        
        self.speak("System status displayed in the conversation area")
        self._log_conversation("System", status_text)
        
    def run(self):
        """Run Beru AI"""
        print(f"🚀 Starting {self.name}...")
        
        if SPEECH_AVAILABLE:
            self.speak(f"Hello! I am {self.name}, your AI assistant. I'm ready to help you.")
        else:
            print(f"Hello! I am {self.name}, your AI assistant. I'm ready to help you.")
            
        # Start GUI if available
        if self.gui:
            try:
                self.gui.mainloop()
            except Exception as e:
                print(f"❌ GUI error: {e}")
                self._console_mode()
        else:
            self._console_mode()
            
    def _console_mode(self):
        """Console mode when GUI is not available"""
        print("\n💻 Running in Console Mode...")
        print("Type 'help' for available commands, 'quit' to exit")
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                if user_input.lower() == 'quit':
                    break
                    
                response = self.process_input(user_input)
                print(f"Beru: {response}")
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")
                
        print("Goodbye!")

def main():
    """Main entry point"""
    print("🤖 Beru AI - Simplified Version")
    print("=" * 50)
    
    try:
        beru = BeruAISimple()
        beru.run()
    except Exception as e:
        print(f"❌ Failed to start Beru AI: {e}")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 Beru AI stopped by user")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)
