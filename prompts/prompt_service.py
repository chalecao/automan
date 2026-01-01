#!/usr/bin/env python3
"""
Prompt service to manage and provide prompt templates
"""

import os
import json

class PromptService:
    def __init__(self, prompts_dir: str = "./prompts/"):
        self.prompts_dir = prompts_dir
        self.prompts = {}
        self.load_prompts()
        self.active_software = None
        
    def load_prompts(self):
        """Load all prompt templates from the prompts directory"""
        try:
            # Load task planner prompt
            with open(os.path.join(self.prompts_dir, "task_planner_prompt.txt"), 'r') as f:
                self.prompts["task_planner"] = f.read()
            
            # Load element detector prompt
            with open(os.path.join(self.prompts_dir, "element_detector_prompt.txt"), 'r') as f:
                self.prompts["element_detector"] = f.read()
                
        except Exception as e:
            print(f"Error loading prompts: {e}")
    
    def get_available_commands_prompt(self) -> str:
        """Get prompt with available commands from all skills"""
        try:
            commands_prompt = "\n## Available Commands:\n"
            for filename in os.listdir("./skills/"):
                if filename.endswith('.json'):
                    with open(os.path.join("./skills/", filename), 'r') as f:
                        config = json.load(f)
                        command_name = config.get('command')
                        description = config.get('description', config.get('name'))
                        commands_prompt += f"- {command_name}: {description}\n"
            return commands_prompt
        except Exception as e:
            print(f"Error loading commands prompt: {e}")
            return ""
    
    def get_prompt(self, prompt_name: str, software: str = None) -> str:
        """Get prompt template with optional software-specific shortcuts"""
        if prompt_name not in self.prompts:
            return ""
        
        prompt = self.prompts[prompt_name]
        
        # Add available commands if no software is specified
        if not software:
            commands_prompt = self.get_available_commands_prompt()
            if commands_prompt:
                prompt = f"{prompt}\n{commands_prompt}"
        
        # Add software-specific shortcuts if software is specified
        if software:
            shortcuts_prompt = self._get_software_shortcuts_prompt(software)
            if shortcuts_prompt:
                prompt = f"{prompt}\n\n## Software-Specific Shortcuts:\n{shortcuts_prompt}"
        
        return prompt
    
    def _get_software_shortcuts_prompt(self, software: str) -> str:
        """Get shortcuts prompt for specific software"""
        try:
            with open(f"./skills/{software}.json", 'r') as f:
                config = json.load(f)
                
            shortcuts = config.get("shortcuts", {})
            if not shortcuts:
                return ""
                
            prompt = f"For {config['name']} software, use these keyboard shortcuts:\n"
            for shortcut_name, keys in shortcuts.items():
                prompt += f"- {shortcut_name}: {' + '.join(keys)}\n"
                
            return prompt
            
        except Exception as e:
            print(f"Error loading software shortcuts: {e}")
            return ""
    
    def set_active_software(self, software: str):
        """Set currently active software"""
        self.active_software = software
    
    def get_active_software(self) -> str:
        """Get currently active software"""
        return self.active_software