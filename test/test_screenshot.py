#!/usr/bin/env python3
"""
Test screenshot functionality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp_service import MCPService
import time

def test_screenshot():
    """Test screenshot functionality"""
    mcp_service = MCPService()
    
    print("=== Testing Screenshot Functionality ===\n")
    
    # Test 1: Full screen screenshot
    print("1. Testing full screen screenshot...")
    try:
        screenshot = mcp_service.get_screenshot()
        print(f"   Success! Screenshot length: {len(screenshot)} characters")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 2: Window-only screenshot
    print("\n2. Testing window-only screenshot...")
    try:
        # Open TextEdit to have a window
        mcp_service.execute_shell_command("open_textedit")
        time.sleep(2)
        
        screenshot = mcp_service.get_screenshot(window_only=True)
        print(f"   Success! Window screenshot length: {len(screenshot)} characters") 
        
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n=== All tests completed ===")

if __name__ == "__main__":
    test_screenshot()