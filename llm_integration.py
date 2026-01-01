#!/usr/bin/env python3
"""
LLM Integration module for task planning and execution
"""

import json
import re
import requests
from openai import OpenAI
from prompts.prompt_service import PromptService

class OllamaProvider:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3", temperature: float = 0.7, top_p: float = 0.9):
        self.base_url = base_url
        self.model = model
        self.temperature = temperature
        self.top_p = top_p
    
    def create_completion(self, messages: list, stream: bool = False) -> str:
        """Create completion using Ollama API"""
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": stream,
            "temperature": self.temperature,
            "top_p": self.top_p
        }
        
        try:
            # Handle different base_url formats
            if self.base_url.endswith('/v1'):
                # OpenAI compatible endpoint
                response = requests.post(f"{self.base_url}/chat/completions", json=payload)
            else:
                # Original Ollama endpoint
                response = requests.post(f"{self.base_url}/api/chat", json=payload)
            
            response.raise_for_status()
            result = response.json()
            
            # Handle different response formats
            if 'choices' in result:
                # OpenAI compatible format
                return result['choices'][0]['message']['content']
            elif isinstance(result, list):
                # Stream response format
                return result[-1]["message"]["content"]
            else:
                # Non-stream response format
                return result["message"]["content"]
        except Exception as e:
            return f"Error: {str(e)}"

class OpenAIProvider:
    def __init__(self, api_key: str, base_url: str = "https://api.openai.com/v1", model: str = "gpt-3.5-turbo", temperature: float = 0.7, top_p: float = 0.9):
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.model = model
        self.temperature = temperature
        self.top_p = top_p
    
    def create_completion(self, messages: list, stream: bool = False) -> str:
        """Create completion using OpenAI API"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=stream,
                temperature=self.temperature,
                top_p=self.top_p
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"

class LLMIntegration:
    def __init__(self, llm_config_path: str = None):
        if llm_config_path and llm_config_path.endswith('.json'):
            # Read configuration from file
            with open(llm_config_path, 'r') as f:
                config = json.load(f)
            
            provider_type = config.get('provider', 'ollama').lower()
            
            if provider_type == 'openai':
                self.llm_provider = OpenAIProvider(
                    api_key=config.get('api_key'),
                    base_url=config.get('base_url', 'https://api.openai.com/v1'),
                    model=config.get('model', 'gpt-3.5-turbo'),
                    temperature=config.get('temperature', 0.3),
                    top_p=config.get('top_p', 0.7)
                )
            else:
                # Default to Ollama
                self.llm_provider = OllamaProvider(
                    base_url=config.get('base_url', 'http://localhost:11434'),
                    model=config.get('model', 'llama3'),
                    temperature=config.get('temperature', 0.3),
                    top_p=config.get('top_p', 0.7)
                )
        else:
            # Default Ollama provider
            self.llm_provider = OllamaProvider(
                temperature=0.3,
                top_p=0.7
            )
        
        # Initialize prompt service
        self.prompt_service = PromptService()
        self.active_software = None
    
    def plan_next_action(self, user_request: str, context: str = "") -> dict:
        """Plan next action based on user request and context"""
        user_prompt = f"User request: {user_request}\nContext: {context}"
        
        # Get task planner prompt with active software shortcuts
        task_planner_prompt = self.prompt_service.get_prompt("task_planner", self.active_software)
        
        # 打印参数
        print(f"Task Planner Prompt: {task_planner_prompt}")
        print(f"User Prompt: {user_prompt}")
        
        response = self.llm_provider.create_completion(
                messages=[
                    {"role": "system", "content": task_planner_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
        
        # 打印原始响应
        print(f"Raw LLM Response: {response}")
        
        return self._parse_response(response)
    
    def detect_element(self, image_base64: str, target_description: str) -> dict:
        """Detect target element in marked screenshot"""
        image_url = f"data:image/png;base64,{image_base64}"
        
        # Get element detector prompt
        element_detector_prompt = self.prompt_service.get_prompt("element_detector")
        
        response = self.llm_provider.create_completion(
                messages=[
                    {"role": "system", "content": element_detector_prompt},
                    {
                        "role": "user",
                        "content": [
                            {"type": "image_url", "image_url": {"url": image_url, "detail": "high"}},
                            {"type": "text", "text": f"Find: {target_description}"}
                        ]
                    }
                ]
            )
        
        return self._parse_response(response)
    
    def _parse_response(self, response) -> dict:
        """Parse LLM response and extract JSON"""
        # Handle response formats
        if isinstance(response, tuple):
            response = response[0]
        
        if not isinstance(response, str):
            response = str(response)
        
        # Clean response
        response = re.sub(r'<think>.*?</think>', '', response, flags=re.DOTALL)
        response = re.sub(r'^```json\s*|\s*```$', '', response, flags=re.MULTILINE)
        response = response.strip()
        
        # Fix common JSON syntax errors
        response = response.replace('}},', '}')  # Remove extra commas
        response = response.replace('},}', '}}')    # Fix trailing commas
        # Fix escaped quotes
        response = response.replace('\"', '"')
        response = response.replace('\`', '`')
        # Fix single quotes
        response = response.replace("'", '"')
        
        try:
            return json.loads(response)
        except json.JSONDecodeError as e:
            # Try to extract JSON from response
            json_match = re.search(r'\{.*\}', response, flags=re.DOTALL)
            if json_match:
                try:
                    return json.loads(json_match.group(0))
                except json.JSONDecodeError:
                    pass
            
            return {
                "error": "Failed to parse response",
                "raw_response": response,
                "error_details": str(e)
            }
    
    def set_active_software(self, software: str):
        """Set currently active software for prompt customization"""
        self.active_software = software
        self.prompt_service.set_active_software(software)