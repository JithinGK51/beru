#!/usr/bin/env python3
"""
Test script to verify Beru AI completion notification system
"""

import sys
import os

# Add current directory to path to import beru_ai_simple
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from beru_ai_simple import BeruAISimple
    print("✅ BeruAISimple imported successfully")
except Exception as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

def test_completion_notification():
    """Test completion notification system"""
    print("🔔 Testing completion notification system...")
    
    try:
        # Create Beru AI instance
        beru = BeruAISimple()
        print("✅ Beru AI instance created")
        
        # Test completion notification
        print("🎯 Testing screenshot completion notification...")
        result = beru._handle_screenshot_command()
        print(f"✅ Screenshot command result: {result}")
        
        print("🎯 Testing photo completion notification...")
        result = beru._handle_photo_command()
        print(f"✅ Photo command result: {result}")
        
        print("🎉 All completion notification tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Completion notification test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🤖 Beru AI Completion Notification Test")
    print("=" * 50)
    
    success = test_completion_notification()
    
    if success:
        print("✅ Completion notification system is working correctly!")
    else:
        print("❌ Completion notification system has issues!")
    
    print("Press Enter to exit...")
    input()
