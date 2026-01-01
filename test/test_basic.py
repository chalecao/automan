#!/usr/bin/env python3
"""
Test basic functionality of the automation software
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mcp_service import MCPService

def test_mcp_service():
    """Test basic MCP service functionality"""
    print("Testing MCP Service...")
    
    mcp = MCPService()
    
    # Test screenshot
    print("1. Testing screenshot...")
    try:
        screenshot = mcp.get_screenshot()
        print(f"   Screenshot captured successfully (length: {len(screenshot[:100])}...)")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test wait
    print("2. Testing wait...")
    try:
        mcp.wait(0.5)
        print("   Wait completed successfully")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test supported commands
    print("3. Testing supported commands...")
    print(f"   Supported commands: {list(mcp.supported_commands.keys())}")
    
    print("\nBasic MCP service tests completed!")

if __name__ == "__main__":
    test_mcp_service()