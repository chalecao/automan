#!/usr/bin/env python3
"""
Test prompt service functionality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from prompts.prompt_service import PromptService

def test_prompt_service():
    """Test prompt service functionality"""
    prompt_service = PromptService()
    
    print("=== Testing Prompt Service ===\n")
    
    # Test 1: Get base task planner prompt
    print("1. Testing base task planner prompt...")
    base_prompt = prompt_service.get_prompt("task_planner")
    print(f"   Success! Prompt length: {len(base_prompt)} characters")
    print(f"   Contains commands: {'Available Commands' in base_prompt}")
    
    # Test 2: Get prompt with software shortcuts
    print("\n2. Testing prompt with software shortcuts...")
    browser_prompt = prompt_service.get_prompt("task_planner", "browser")
    print(f"   Success! Prompt length: {len(browser_prompt)} characters")
    print(f"   Contains shortcuts: {'Software-Specific Shortcuts' in browser_prompt}")
    print(f"   Contains browser shortcuts: {'new_tab' in browser_prompt}")
    
    # Test 3: Test element detector prompt
    print("\n3. Testing element detector prompt...")
    element_prompt = prompt_service.get_prompt("element_detector")
    print(f"   Success! Prompt length: {len(element_prompt)} characters")
    
    # Test 4: Print sample prompt
    print("\n4. Sample prompt with commands:")
    print(base_prompt[:500] + "...")
    
    print("\n=== All tests completed ===")

if __name__ == "__main__":
    test_prompt_service()