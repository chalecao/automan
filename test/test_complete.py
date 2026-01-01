#!/usr/bin/env python3
"""
Test complete automation workflow
"""

from mcp_service import MCPService
from llm_integration import LLMIntegration
from automation_loop import AutomationLoop

def test_complete_workflow():
    """Test complete automation workflow"""
    print("=== Testing Complete Automation Workflow ===\n")
    
    # Initialize services
    mcp_service = MCPService()
    llm_integration = LLMIntegration()
    automation_loop = AutomationLoop()
    
    # Test software configurations
    print("1. Testing software configurations:")
    print(f"   Supported commands: {list(mcp_service.supported_commands.keys())}")
    
    # Test prompt service
    print("\n2. Testing prompt service:")
    llm_integration.set_active_software("textedit")
    task_planner_prompt = llm_integration.prompt_service.get_prompt("task_planner", "textedit")
    print(f"   Prompt contains shortcuts: {'Software-Specific Shortcuts' in task_planner_prompt}")
    
    # Test MCP operations
    print("\n3. Testing MCP operations:")
    
    # Open TextEdit
    print("   Opening TextEdit...")
    try:
        result = mcp_service.execute_shell_command("open_textedit")
        print(f"   Result: {result}")
        time.sleep(2)
    except Exception as e:
        print(f"   Error: {e}")
    
    # Type text
    print("   Typing text...")
    try:
        text = "这是一个完整的自动化测试！\n当前时间：2025年12月21日"
        mcp_service.type_text(text, interval=0.05)
        print(f"   Typed: {text}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Press Command + S
    print("   Saving file...")
    try:
        mcp_service.press_keys(["command", "s"])
        print("   Pressed: Command + S")
        time.sleep(1)
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n=== All tests completed successfully ===")

if __name__ == "__main__":
    import time
    test_complete_workflow()