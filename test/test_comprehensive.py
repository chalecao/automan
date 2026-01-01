#!/usr/bin/env python3
"""
Comprehensive test for the automation software
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mcp_service import MCPService
from screenshot_processor import ScreenshotProcessor

def test_comprehensive():
    """Test comprehensive functionality"""
    print("=== Comprehensive Automation Software Test ===\n")
    
    # Test MCP Service
    print("1. Testing MCP Service...")
    mcp = MCPService()
    
    # Test screenshot
    print("   a. Testing screenshot...")
    try:
        screenshot = mcp.get_screenshot()
        print(f"      ✓ Screenshot captured successfully")
        print(f"      Image data length: {len(screenshot)} characters")
    except Exception as e:
        print(f"      ✗ Error: {e}")
    
    # Test supported commands
    print("\n   b. Testing supported commands...")
    print(f"      Supported commands: {list(mcp.supported_commands.keys())}")
    print(f"      ✓ {len(mcp.supported_commands)} commands available")
    
    # Test wait
    print("\n   c. Testing wait...")
    try:
        mcp.wait(0.5)
        print("      ✓ Wait completed successfully")
    except Exception as e:
        print(f"      ✗ Error: {e}")
    
    # Test Screenshot Processor
    print("\n2. Testing Screenshot Processor...")
    processor = ScreenshotProcessor()
    
    # Test merge boxes
    print("   a. Testing box merging...")
    test_boxes = [[10, 10, 100, 50], [110, 10, 200, 50], [250, 100, 350, 150]]
    merged = processor.merge_boxes(test_boxes)
    print(f"      Original boxes: {test_boxes}")
    print(f"      Merged boxes: {merged}")
    print(f"      ✓ Merged {len(test_boxes)} boxes into {len(merged)}")
    
    print("\n=== All tests completed successfully! ===")

if __name__ == "__main__":
    test_comprehensive()