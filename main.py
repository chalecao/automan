#!/usr/bin/env python3
"""
Main entry point for automation software
"""

import sys
import os

# Add parent directory to path to import cradle module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import argparse
from automation_loop import AutomationLoop

def main():
    parser = argparse.ArgumentParser(description='Automation Software - Execute automated tasks')
    parser.add_argument('--request', type=str, required=True, help='User request/goal')
    parser.add_argument('--config', type=str, default='./conf/ollama_config_lm.json', help='LLM config file path')
    parser.add_argument('--max-iterations', type=int, default=10, help='Maximum iterations for task execution')
    
    args = parser.parse_args()
    
    # Initialize automation loop
    automation = AutomationLoop(args.config)
    
    try:
        # Run automation
        automation.run(args.request, args.max_iterations)
    except KeyboardInterrupt:
        print("\nAutomation interrupted by user")
    except Exception as e:
        print(f"\nAutomation failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()