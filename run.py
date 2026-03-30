#!/usr/bin/env python
"""
Startup Intelligence Research Assistant
Runner script to simplify launching the application
"""

import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

# ANSI colors for terminal output
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
ENDC = "\033[0m"

def print_colored(text, color):
    """Print colored text to the console."""
    print(f"{color}{text}{ENDC}")

def run_server():
    """Run the FastAPI server."""
    print_colored("\n🚀 Starting Startup Intelligence Research Assistant API server...", GREEN)
    try:
        subprocess.run(["uvicorn", "app.main:app", "--reload"], check=True)
    except KeyboardInterrupt:
        print_colored("\n🛑 Server stopped by user", YELLOW)
    except subprocess.CalledProcessError:
        print_colored("\n❌ Failed to start the server. Make sure uvicorn is installed.", RED)
        print_colored("   Run: pip install -r requirements.txt", BLUE)
    except FileNotFoundError:
        print_colored("\n❌ Uvicorn not found. Make sure to install the requirements:", RED)
        print_colored("   Run: pip install -r requirements.txt", BLUE)

def check_dependencies():
    """Check if all required dependencies are installed."""
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import aiohttp
        return True
    except ImportError as e:
        print_colored(f"\n❌ Missing dependency: {str(e)}", RED)
        print_colored("Please install all required dependencies:", YELLOW)
        print_colored("pip install -r requirements.txt", BLUE)
        return False

def check_api_key():
    """Check if the OpenAI API key is configured."""
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print_colored("\n⚠️  Warning: OPENAI_API_KEY not found in .env file", YELLOW)
        print_colored("The application will use mock data instead of real AI-powered research.", YELLOW)
        print_colored("To use real AI capabilities, add your OpenAI API key to the .env file:", BLUE)
        print_colored("OPENAI_API_KEY=your_api_key_here", BLUE)
        return False
    elif api_key.startswith("sk-placeholder"):
        print_colored("\n⚠️  Using placeholder OpenAI API key", YELLOW)
        print_colored("The application will use mock data instead of real AI-powered research.", YELLOW)
        return False
    return True

def main():
    """Main entry point for the application."""
    print_colored("\n📊 Startup Intelligence Research Assistant", GREEN)
    print_colored("=" * 45, BLUE)
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Check API key
    check_api_key()
    
    # Run the server
    run_server()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print_colored("\n\n🛑 Application terminated by user", YELLOW)
        sys.exit(0) 