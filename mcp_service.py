#!/usr/bin/env python3
"""
MCP (Model Context Protocol) Service for automation operations
"""

import os
import subprocess
import base64
import json
from PIL import ImageGrab, Image
import io
import pyautogui
import time

class MCPService:
    def __init__(self, skills_dir: str = "./skills/"):
        self.skills_dir = skills_dir
        self.supported_commands = {}
        self.software_configs = {}
        self.load_software_configs()
    
    def load_software_configs(self):
        """Load software configurations from skills directory"""
        try:
            for filename in os.listdir(self.skills_dir):
                if filename.endswith('.json'):
                    with open(os.path.join(self.skills_dir, filename), 'r') as f:
                        config = json.load(f)
                        command_name = config.get('command')
                        if command_name:
                            self.supported_commands[command_name] = config.get('launch', [])
                            self.software_configs[config.get('name')] = config
                            
        except Exception as e:
            print(f"Error loading software configurations: {e}")
    
    def get_software_shortcuts(self, software_name: str) -> dict:
        """Get shortcuts for specific software"""
        config = self.software_configs.get(software_name)
        if config:
            return config.get('shortcuts', {})
        return {}
        
    def get_screenshot(self, window_only: bool = False) -> str:
        """Capture screen and return base64 encoded image"""
        try:
            if window_only:
                # Capture only the frontmost window using screencapture command
                # Use -l option with PID to capture without interaction
                temp_file = "/tmp/screenshot.png"
                try:
                    # Get frontmost application PID using AppleScript
                    pid_result = subprocess.run(
                        ['osascript', '-e', 'tell application "System Events" to get unix id of first application process whose frontmost is true'],
                        capture_output=True, text=True, check=True
                    )
                    pid = pid_result.stdout.strip()
                    
                    print(f"Capturing window with PID: {pid}")
                    
                    if pid:
                        # Capture the window with specified PID
                        subprocess.run(["screencapture", "-o", "-l", pid, temp_file], capture_output=True, check=True)
                    else:
                        # Fallback to full screen capture
                        subprocess.run(["screencapture", temp_file], capture_output=True, check=True)
                        
                except subprocess.CalledProcessError:
                    # Fallback to full screen capture if any error
                    subprocess.run(["screencapture", temp_file], capture_output=True, check=True)
                
                with open(temp_file, 'rb') as f:
                    img_data = f.read()
                img_base64 = base64.b64encode(img_data).decode('utf-8')
                # temp_file 保存到当前目录一份, 用时间戳命名
                with open(f"current_screenshot_{int(time.time())}.png", 'wb') as f:
                    f.write(img_data)
                # 添加日志
                print(f"Captured window screenshot to current_screenshot_{int(time.time())}.png")
                
                os.unlink(temp_file)
                return f"data:image/png;base64,{img_base64}"
            else:
                # Try ImageGrab first (macOS)
                screenshot = ImageGrab.grab()
                buffer = io.BytesIO()
                screenshot.save(buffer, format='PNG')
                
                # temp_file 保存到当前目录一份, 用时间戳命名
                with open(f"current_screenshot_{int(time.time())}.png", 'wb') as f:
                    f.write(buffer.getvalue())
                # 添加日志
                print(f"Captured window screenshot to current_screenshot_{int(time.time())}.png")
                
                img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
                return f"data:image/png;base64,{img_base64}"
        except Exception as e:
            print(f"Screenshot failed: {e}")
            # Fallback to full screen capture
            temp_file = "/tmp/screenshot.png"
            subprocess.run(["screencapture", temp_file], capture_output=True, check=True)
            with open(temp_file, 'rb') as f:
                img_data = f.read()
            img_base64 = base64.b64encode(img_data).decode('utf-8')
            os.unlink(temp_file)
            return f"data:image/png;base64,{img_base64}"
    
    def move_mouse(self, x: int, y: int, duration: float = 0.5):
        """Move mouse to specific position"""
        pyautogui.moveTo(x, y, duration=duration)
    
    def click_mouse(self, x: int, y: int, button: str = 'left', clicks: int = 1):
        """Click mouse at specific position"""
        pyautogui.click(x, y, clicks=clicks, button=button)
    
    def type_text(self, text: str, interval: float = 0.05):
        """Type text with optional interval between characters"""
        import pyperclip
        import time
        
        try:
            # Save current clipboard content
            original_clipboard = pyperclip.paste()
            
            # Copy text to clipboard
            pyperclip.copy(text)
            
            # Paste using Command+V
            pyautogui.hotkey('command', 'v')
            
            # Wait for paste to complete
            time.sleep(0.5)
            
            # Restore original clipboard content
            pyperclip.copy(original_clipboard)
            
        except Exception as e:
            # Fallback to pyautogui.write if clipboard fails
            pyautogui.write(text, interval=interval)
    
    def press_keys(self, keys: list):
        """Press key combination"""
        pyautogui.hotkey(*keys)
    
    def execute_shell_command(self, command: str, args: list = None) -> str:
        """Execute safe shell commands"""
        if command not in self.supported_commands:
            raise ValueError(f"Command '{command}' not supported")
        
        cmd = self.supported_commands[command]
        if args:
            # 如果args 是 字符串，变成 【】
            if isinstance(args, str):
                args = [args]
            cmd.extend(args)
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return result.stdout
        except subprocess.CalledProcessError as e:
            return f"Error: {e.stderr}"
    
    def wait(self, seconds: float):
        """Wait for specified time"""
        time.sleep(seconds)