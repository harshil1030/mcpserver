# MCP Server AI Assistant

This is an MCP (Model Context Protocol) server that provides an AI assistant powered by Google's Gemini model. The assistant can respond to general queries and includes a specialized tool for scanning and summarizing EXE files in a specified directory.

## Features

- **General AI Responses**: Uses Gemini 2.5 Flash model to answer user queries.
- **EXE File Scanner**: When the user mentions "exe" in their query, the assistant scans the `D:\apps` directory for executable files and provides a summarized response.

## Setup

1. Install required dependencies:
   ```
   pip install google-generativeai
   ```

2. Replace `"YOUR_API_KEY"` in `assistant.py` with your actual Google Gemini API key.

3. Run the assistant:
   ```
   python assistant.py
   ```

## Usage

- Run the script and enter your query when prompted.
- For EXE scanning, include "exe" in your input, e.g., "Show me the exe files".

## Files

- `assistant.py`: Main script for the AI assistant.
- `tools.py`: Contains the `scan_exe_files` function.
- `scanner.py`: Additional scanning utilities.
- `debugmodels.py`: Debugging models or utilities.