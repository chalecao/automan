#!/usr/bin/env python3
"""
Test LLM temperature and top_p configuration
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from llm_integration import OllamaProvider, OpenAIProvider, LLMIntegration

def test_temperature_config():
    """Test temperature and top_p configuration"""
    print("=== Testing Temperature and Top_p Configuration ===\n")
    
    # Test 1: Ollama Provider with custom temperature
    print("1. Testing Ollama Provider with custom temperature...")
    ollama_provider = OllamaProvider(temperature=0.1, top_p=0.5)
    print(f"   Temperature: {ollama_provider.temperature}")
    print(f"   Top_p: {ollama_provider.top_p}")
    
    # Test 2: OpenAI Provider with custom temperature
    print("\n2. Testing OpenAI Provider with custom temperature...")
    try:
        openai_provider = OpenAIProvider(api_key="test_key", temperature=0.9, top_p=0.95)
        print(f"   Temperature: {openai_provider.temperature}")
        print(f"   Top_p: {openai_provider.top_p}")
    except Exception as e:
        print(f"   OpenAI test skipped: {e}")
    
    # Test 3: LLMIntegration with default settings
    print("\n3. Testing LLMIntegration default settings...")
    llm = LLMIntegration()
    print(f"   Default temperature: {llm.llm_provider.temperature}")
    print(f"   Default top_p: {llm.llm_provider.top_p}")
    
    print("\n=== Configuration tests completed ===")

if __name__ == "__main__":
    test_temperature_config()