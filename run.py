"""Quick start script for HealthBizHub RAG Chatbot."""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.chatbot import HealthBizHubChatbot


def main():
    """Quick start the chatbot."""
    print("\n" + "="*60)
    print("  HealthBizHub RAG Chatbot - Quick Start")
    print("="*60 + "\n")
    
    # Check for .env file
    if not Path(".env").exists():
        print("⚠️  Error: .env file not found!")
        print("Please copy .env.example to .env and add your API keys.\n")
        print("Run: cp .env.example .env")
        return
    
    # Check for API key
    from dotenv import load_dotenv
    load_dotenv()
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Error: OPENAI_API_KEY not found in .env file!")
        print("Please add your OpenAI API key to the .env file.\n")
        return
    
    try:
        # Initialize and setup chatbot
        print("Initializing chatbot...")
        chatbot = HealthBizHubChatbot()
        
        print("Setting up components (this may take a minute)...")
        chatbot.setup()
        
        # Start interactive chat
        chatbot.interactive_chat()
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nFor more options, run: python -m src.main --help")


if __name__ == "__main__":
    main()
