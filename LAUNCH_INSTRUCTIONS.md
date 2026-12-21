# Launch Instructions - The Forge

## Quick Start

1. Copy `.env.example` to `.env` and add at least one LLM API key (or use local Ollama models):
   ```powershell
   Copy-Item .env.example .env
   ```

2. Start the Forge HTTP Server & Dashboard:
   ```powershell
   python forge_server.py
   ```
   Or use the automated launcher script:
   ```powershell
   .\launch.ps1
   ```

3. Open the live dashboard in your browser:
   - `http://localhost:8777`
