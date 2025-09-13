#!/usr/bin/env python3
"""
Test script to verify Beru AI speech functionality
"""

import pyttsx3
import time

def test_speech():
    """Test basic speech functionality"""
    print("🎤 Testing speech functionality...")
    
    try:
        # Initialize speech engine
        engine = pyttsx3.init()
        print("✅ Speech engine initialized")
        
        # Set properties
        engine.setProperty('rate', 140)
        engine.setProperty('volume', 0.95)
        print("✅ Speech properties set")
        
        # Test basic speech
        test_message = "Hello, this is a test of Beru AI speech system."
        print(f"🎤 Speaking: {test_message}")
        
        engine.say(test_message)
        engine.runAndWait()
        print("✅ Basic speech test completed")
        
        # Test completion message
        completion_message = "COMMAND COMPLETED! Screenshot taken successfully!"
        print(f"🎤 Speaking completion: {completion_message}")
        
        engine.setProperty('rate', 130)
        engine.setProperty('volume', 1.0)
        engine.say(completion_message)
        engine.runAndWait()
        print("✅ Completion speech test completed")
        
        print("🎉 All speech tests passed!")
        
    except Exception as e:
        print(f"❌ Speech test failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("🤖 Beru AI Speech Test")
    print("=" * 40)
    
    success = test_speech()
    
    if success:
        print("✅ Speech system is working correctly!")
    else:
        print("❌ Speech system has issues!")
    
    print("Press Enter to exit...")
    input()
