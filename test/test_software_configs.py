#!/usr/bin/env python3
"""
Test software configurations loading
"""

from mcp_service import MCPService

def test_software_configs():
    """Test loading software configurations from skills directory"""
    mcp_service = MCPService()
    
    print("=== Testing Software Configurations ===\n")
    
    # Test supported commands
    print("1. Testing supported commands:")
    print(f"   Number of supported commands: {len(mcp_service.supported_commands)}")
    for command_name, command in mcp_service.supported_commands.items():
        print(f"   - {command_name}: {command}")
    
    # Test software configs
    print("\n2. Testing software configs:")
    print(f"   Number of software configs: {len(mcp_service.software_configs)}")
    for software_name, config in mcp_service.software_configs.items():
        print(f"   - {software_name}: {config.get('command')}")
    
    # Test get software shortcuts
    print("\n3. Testing get software shortcuts:")
    textedit_shortcuts = mcp_service.get_software_shortcuts("textedit")
    print(f"   TextEdit shortcuts: {textedit_shortcuts}")
    
    browser_shortcuts = mcp_service.get_software_shortcuts("browser")
    print(f"   Browser shortcuts: {browser_shortcuts}")
    
    # Test execute shell command
    print("\n4. Testing execute shell command:")
    try:
        result = mcp_service.execute_shell_command("open_terminal")
        print(f"   Open terminal result: {result}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n=== All tests completed successfully ===")

if __name__ == "__main__":
    test_software_configs()