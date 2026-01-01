#!/usr/bin/env python3
"""
Test script for MCP service operations
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp_service import MCPService
import time

def test_mcp_operations():
    """Test various MCP operations"""
    mcp = MCPService()
    
    print("=== Testing MCP Service Operations ===\n")
    
    # Test 1: Open browser
    print("1. Testing open_browser...")
    try:
        result = mcp.execute_shell_command("open_browser", ["http://fc2doc.com"])
        print(f"   Result: {result}")
        time.sleep(2)  # Wait for browser to open
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 2: Open TextEdit
    # print("\n2. Testing open_textedit...")
    # try:
    #     result = mcp.execute_shell_command("open_textedit")
    #     print(f"   Result: {result}")
    #     time.sleep(2)  # Wait for TextEdit to open
    # except Exception as e:
    #     print(f"   Error: {e}")
    
    # Test 3: Type text
    print("\n3. Testing type_text...")
    try:
        text = "这是一个测试文本！\n当前时间：2025年12月21日\n我准备睡觉了。"
        mcp.type_text(text, interval=0.05)
        print(f"   Typed: {text}")
        time.sleep(1)
        # input return key
        mcp.press_keys(["return"])
        time.sleep(1)
        # scroll down one page
        mcp.press_keys(["command", "down"])
        time.sleep(1)
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 4: Press keys (Command + S to save)
    # print("\n4. Testing press_keys (Command + S)...")
    # try:
    #     mcp.press_keys(["command", "s"])
    #     print("   Pressed: Command + S")
    #     time.sleep(1)
    # except Exception as e:
    #     print(f"   Error: {e}")
    
    # # Test 5: Wait
    # print("\n5. Testing wait...")
    # try:
    #     mcp.wait(2)
    #     print("   Waited for 2 seconds")
    # except Exception as e:
    #     print(f"   Error: {e}")
    
    # # Test 6: Open terminal
    # print("\n6. Testing open_terminal...")
    # try:
    #     result = mcp.execute_shell_command("open_terminal")
    #     print(f"   Result: {result}")
    #     time.sleep(2)
    # except Exception as e:
    #     print(f"   Error: {e}")
    
    # # Test 7: Open notes
    # print("\n7. Testing open_notes...")
    # try:
    #     result = mcp.execute_shell_command("open_notes")
    #     print(f"   Result: {result}")
    #     time.sleep(2)
    # except Exception as e:
    #     print(f"   Error: {e}")
    
    # print("\n=== All tests completed ===")

if __name__ == "__main__":
    test_mcp_operations()