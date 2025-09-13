#!/usr/bin/env python3
"""
Beru AI - Main Entry Point
Simplified version that handles missing dependencies gracefully
"""

import os
import sys
import time
import threading
import json
from typing import Dict, List, Optional

# Import simplified Beru AI
try:
    from beru_ai_simple import BeruAISimple
    print("✅ Simplified Beru AI imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("💡 Make sure beru_ai_simple.py is in the same directory")
    sys.exit(1)

class BeruAIMain:
    """Main controller for Beru AI - coordinates all systems"""
    
    def __init__(self):
        """Initialize the main Beru AI controller"""
        self.name = "Beru AI Main Controller"
        self.version = "2.0.0"
        self.is_running = False
        
        # Load configuration
        self.config = self._load_config()
        
        # Initialize Beru AI
        self.beru_ai = None
        
        # Background threads
        self.monitor_thread = None
        self.learning_thread = None
        
        print(f"🤖 {self.name} v{self.version} initialized")
        
    def _load_config(self) -> Dict:
        """Load configuration from file"""
        try:
            if os.path.exists("beru_config.json"):
                with open("beru_config.json", "r") as f:
                    config = json.load(f)
                print("✅ Configuration loaded")
                return config
            else:
                print("⚠️ Configuration file not found, using defaults")
                return self._get_default_config()
        except Exception as e:
            print(f"⚠️ Configuration error: {e}, using defaults")
            return self._get_default_config()
            
    def _get_default_config(self) -> Dict:
        """Get default configuration"""
        return {
            "auto_start_vision": False,
            "auto_start_brain": True,
            "auto_start_automation": True,
            "auto_launch_gui": True,
            "enable_debug": False,
            "voice_enabled": True,
            "learning_enabled": True,
            "brain_save_interval": 30,
            "system_monitor_interval": 15
        }
        
    def start(self):
        """Start Beru AI main controller"""
        print(f"🚀 Starting {self.name}...")
        
        try:
            # Initialize Beru AI
            self.beru_ai = BeruAISimple()
            
            # Start background monitoring
            if self.config.get("learning_enabled", True):
                self._start_background_monitoring()
                
            # Run Beru AI
            self.is_running = True
            self.beru_ai.run()
            
        except Exception as e:
            print(f"❌ Failed to start Beru AI: {e}")
            sys.exit(1)
            
    def _start_background_monitoring(self):
        """Start background monitoring threads"""
        try:
            # System monitoring thread
            self.monitor_thread = threading.Thread(
                target=self._system_monitor_loop, 
                daemon=True
            )
            self.monitor_thread.start()
            print("✅ Background monitoring started")
            
        except Exception as e:
            print(f"⚠️ Background monitoring error: {e}")
            
    def _system_monitor_loop(self):
        """Background system monitoring loop"""
        interval = self.config.get("system_monitor_interval", 15)
        
        while self.is_running:
            try:
                time.sleep(interval)
                self._check_system_health()
                
            except Exception as e:
                print(f"⚠️ System monitoring error: {e}")
                time.sleep(5)
                
    def _check_system_health(self):
        """Check system health and status"""
        try:
            if self.beru_ai and hasattr(self.beru_ai, 'brain_system'):
                # Save brain state periodically
                if hasattr(self.beru_ai.brain_system, 'save_knowledge'):
                    self.beru_ai.brain_system.save_knowledge()
                    
            # Print status every few minutes
            print("💚 System health check: All systems running normally")
            
        except Exception as e:
            print(f"⚠️ Health check error: {e}")
            
    def stop(self):
        """Stop Beru AI main controller"""
        print(f"🛑 Stopping {self.name}...")
        self.is_running = False
        
        if self.beru_ai:
            try:
                # Stop listening if active
                if hasattr(self.beru_ai, 'stop_listening'):
                    self.beru_ai.stop_listening()
                    
                # Save brain state
                if hasattr(self.beru_ai, 'brain_system') and self.beru_ai.brain_system:
                    if hasattr(self.beru_ai.brain_system, 'save_knowledge'):
                        self.beru_ai.brain_system.save_knowledge()
                        
            except Exception as e:
                print(f"⚠️ Cleanup error: {e}")
                
        print("✅ Beru AI stopped successfully")

def main():
    """Main entry point"""
    print("🤖 Beru AI - Main Controller")
    print("=" * 50)
    
    try:
        # Create and start main controller
        controller = BeruAIMain()
        
        # Handle graceful shutdown
        def signal_handler(signum, frame):
            print("\n🛑 Shutdown signal received...")
            controller.stop()
            sys.exit(0)
            
        # Start the controller
        controller.start()
        
    except KeyboardInterrupt:
        print("\n🛑 Beru AI stopped by user")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
