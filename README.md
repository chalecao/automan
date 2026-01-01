# Automation Software

## Overview
This is an AI-powered automation software that can execute tasks through natural language requests. It integrates with LLMs for task planning, handles screenshot processing, provides mouse/keyboard control, and executes system commands.

## Project Structure

```
automan/
├── skills/                 # Software configurations and shortcuts
│   ├── browser.json
│   ├── textedit.json
│   ├── terminal.json
│   ├── notes.json
│   ├── finder.json
│   ├── calendar.json
│   └── mail.json
├── prompts/               # Prompt templates and service
│   ├── task_planner_prompt.txt
│   ├── element_detector_prompt.txt
│   └── prompt_service.py
├── conf/                  # LLM configuration files
│   └── ollama_config_lm.json
├── mcp_service.py         # Model Context Protocol service
├── llm_integration.py     # LLM integration module
├── automation_loop.py     # Main automation loop
├── main.py               # Main entry point
├── requirements.txt      # Project dependencies
└── README.md            # This file
```

## Key Features

1. **LLM Integration**: Supports both Ollama and OpenAI SDK with configuration file handling
2. **Software Configuration**: Each software has its own JSON configuration file with launch commands and shortcuts
3. **Prompt Service**: Dynamic prompt generation with software-specific shortcuts
4. **Chinese Input Support**: Uses clipboard-based text input for reliable Chinese character support
5. **Error Handling**: Robust error handling with graceful recovery mechanisms

## Software Configurations

Each software configuration file in `skills/` directory contains:
- `name`: Software name
- `command`: Command identifier
- `launch`: Launch command for the software
- `shortcuts`: Keyboard shortcuts for common operations

Example `textedit.json`:
```json
{
  "name": "textedit",
  "command": "open_textedit",
  "launch": ["open", "-a", "TextEdit"],
  "shortcuts": {
    "new": ["command", "n"],
    "open": ["command", "o"],
    "save": ["command", "s"],
    "save_as": ["command", "shift", "s"]
  }
}
```

## Prompt Service

The prompt service dynamically generates prompts with software-specific shortcuts when a software is active. This allows the LLM to use appropriate keyboard shortcuts for the current software.

## Usage

```bash
python main.py --request "打开浏览器并搜索天气" --config ./conf/lmstudio_config.json
```

## Testing

```bash
# Test MCP service operations
python test_mcp_operations.py

# Test prompt service
python test_prompt_service.py

# Test software configurations
python test_software_configs.py
```

## Dependencies

- Python 3.8+
- pyautogui
- pyperclip
- pillow
- requests
- openai

Install dependencies:
```bash
pip install -r requirements.txt
```