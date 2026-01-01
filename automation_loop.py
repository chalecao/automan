#!/usr/bin/env python3
"""
Main automation loop for task execution
"""

import os
import tempfile
from mcp_service import MCPService
from screenshot_processor import ScreenshotProcessor
from llm_integration import LLMIntegration

class AutomationLoop:
    def __init__(self, llm_config_path: str = "./conf/ollama_config_lm.json"):
        self.mcp_service = MCPService()
        self.screenshot_processor = ScreenshotProcessor()
        self.llm_integration = LLMIntegration(llm_config_path)
        self.task_history = []
    
    def run(self, user_request: str, max_iterations: int = 10):
        """Run the automation loop"""
        print(f"Starting automation for: {user_request}")
        print(f"Max iterations: {max_iterations}")
        
        for iteration in range(max_iterations):
            print(f"\n--- Iteration {iteration + 1} ---")
            
            # Create context with history
            context = f"Task history: {self.task_history}"
            
            # Plan next action
            plan_response = self.llm_integration.plan_next_action(user_request, context)
            
            if plan_response.get("task_completed"):
                print(f"Task completed: {plan_response.get('reasoning')}")
                break
            
            if "error" in plan_response:
                print(f"LLM Error: {plan_response['error']}")
                print(f"Raw response: {plan_response['raw_response']}")
                break
            
            next_action = plan_response.get("next_action")
            parameters = plan_response.get("parameters", {})
            reasoning = plan_response.get("reasoning", "No reasoning provided")
            
            print(f"Next action: {next_action}")
            print(f"Parameters: {parameters}")
            print(f"Reasoning: {reasoning}")
            if "target_description" in parameters:
                print(f"Verification target: {parameters['target_description']}")
            
            # Execute action
            try:
                if next_action == "execute_shell_command":
                    if "command" not in parameters:
                        raise ValueError("Missing 'command' parameter for execute_shell_command")
                    result = self.mcp_service.execute_shell_command(
                        parameters["command"], parameters.get("args", [])
                    )
                    print(f"Command result: {result}")
                    
                elif next_action == "move_mouse":
                    if "x" not in parameters or "y" not in parameters:
                        raise ValueError("Missing 'x' or 'y' parameters for move_mouse")
                    self.mcp_service.move_mouse(
                        parameters["x"], parameters["y"], 
                        parameters.get("duration", 0.5)
                    )
                    
                elif next_action == "click_mouse":
                    if "x" not in parameters or "y" not in parameters:
                        raise ValueError("Missing 'x' or 'y' parameters for click_mouse")
                    self.mcp_service.click_mouse(
                        parameters["x"], parameters["y"], 
                        parameters.get("button", "left"),
                        parameters.get("clicks", 1)
                    )
                    
                elif next_action == "type_text":
                    if "text" not in parameters:
                        raise ValueError("Missing 'text' parameter for type_text")
                    self.mcp_service.type_text(
                        parameters["text"], 
                        parameters.get("interval", 0.05)
                    )
                    
                elif next_action == "press_keys":
                    if "keys" not in parameters:
                        raise ValueError("Missing 'keys' parameter for press_keys")
                    self.mcp_service.press_keys(parameters["keys"])
                    
                elif next_action == "wait":
                    if "seconds" not in parameters:
                        raise ValueError("Missing 'seconds' parameter for wait")
                    self.mcp_service.wait(parameters["seconds"])
                    
                elif next_action == "get_screenshot":
                    # Get current screenshot
                    screenshot_base64 = self.mcp_service.get_screenshot(window_only=True)
                    
                elif next_action == "detect_element":
                    # Special case: need to detect element from screenshot
                    if "target_description" not in parameters:
                        raise ValueError("Missing 'target_description' parameter for detect_element")
                    
                    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
                        tmp_path = tmp.name
                    
                    try:
                        # Save screenshot to temp file
                        import base64
                        if ',' in screenshot_base64:
                            img_data = base64.b64decode(screenshot_base64.split(',')[1])
                        else:
                            img_data = base64.b64decode(screenshot_base64)
                        
                        with open(tmp_path, 'wb') as f:
                            f.write(img_data)
                        
                        # Process screenshot to get marked image
                        marked_image_base64, text_boxes = self.screenshot_processor.process_screenshot(tmp_path)
                        
                        # Detect element
                        element_response = self.llm_integration.detect_element(
                            marked_image_base64, parameters["target_description"]
                        )
                        
                        if "index" in element_response:
                            index = element_response["index"]
                            if 1 <= index <= len(text_boxes):
                                x1, y1, x2, y2 = text_boxes[index - 1]
                                # Calculate center point
                                center_x = (x1 + x2) // 2
                                center_y = (y1 + y2) // 2
                                print(f"Found element at index {index}, center: ({center_x}, {center_y})")
                                
                                # Store for next iteration
                                parameters["element_coords"] = (center_x, center_y)
                                self.task_history.append(f"Detected element at ({center_x}, {center_y})")
                            else:
                                print(f"Invalid index {index} (valid range: 1-{len(text_boxes)})")
                        else:
                            print(f"Element detection failed: {element_response}")
                    finally:
                        # Clean up temp file
                        if os.path.exists(tmp_path):
                            os.unlink(tmp_path)
                    
                else:
                    print(f"Unknown action: {next_action}")
                    self.task_history.append(f"Unknown action: {next_action}")
                    continue
                    
                # Add to history
                self.task_history.append(f"Executed {next_action} with parameters: {parameters}")
                
                # Wait after action
                self.mcp_service.wait(1.0)
                
                # Verify action result if target_description is provided
                if "target_description" in parameters:
                    print(f"Verifying action result for: {parameters['target_description']}")
                    
                    # Get screenshot
                    screenshot_base64 = self.mcp_service.get_screenshot(window_only=True)
                    
                    # Detect element
                    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
                        tmp_path = tmp.name
                    
                    try:
                        import base64
                        if ',' in screenshot_base64:
                            img_data = base64.b64decode(screenshot_base64.split(',')[1])
                        else:
                            img_data = base64.b64decode(screenshot_base64)
                        
                        with open(tmp_path, 'wb') as f:
                            f.write(img_data)
                        
                        # Process screenshot
                        marked_image_base64, text_boxes = self.screenshot_processor.process_screenshot(tmp_path)
                        
                        # Detect element
                        element_response = self.llm_integration.detect_element(
                            marked_image_base64, parameters["target_description"]
                        )
                        
                        if "index" in element_response:
                            index = element_response["index"]
                            if 1 <= index <= len(text_boxes):
                                x1, y1, x2, y2 = text_boxes[index - 1]
                                center_x = (x1 + x2) // 2
                                center_y = (y1 + y2) // 2
                                print(f"Verification successful: Found element at ({center_x}, {center_y})")
                                self.task_history.append(f"Verification successful: Found element '{parameters['target_description']}' at ({center_x}, {center_y})")
                            else:
                                print(f"Verification failed: Invalid index {index} (valid range: 1-{len(text_boxes)})")
                                self.task_history.append(f"Verification failed: Invalid index {index} for target '{parameters['target_description']}'")
                        else:
                            print(f"Verification failed: {element_response}")
                            self.task_history.append(f"Verification failed: {element_response} for target '{parameters['target_description']}'")
                    finally:
                        if os.path.exists(tmp_path):
                            os.unlink(tmp_path)
                
            except ValueError as e:
                print(f"Parameter error: {e}")
                self.task_history.append(f"Parameter error: {e}")
                continue
            except Exception as e:
                print(f"Error executing action: {e}")
                import traceback
                traceback.print_exc()
                self.task_history.append(f"Error executing {next_action}: {str(e)}")
                # Continue to next iteration instead of breaking
                continue
                
        else:
            print(f"Max iterations ({max_iterations}) reached. Task incomplete.")
    
    def reset(self):
        """Reset task history"""
        self.task_history = []