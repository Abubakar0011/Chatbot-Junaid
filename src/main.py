"""Main entry point for the HealthBizHub RAG Chatbot."""

import argparse
import sys
from pathlib import Path

from src.chatbot import HealthBizHubChatbot
from src.utils.logger import setup_logger


def main():
    """Main function to run the chatbot."""
    parser = argparse.ArgumentParser(
        description="HealthBizHub RAG Chatbot - An intelligent assistant for HealthBizHub information"
    )
    parser.add_argument(
        "--config",
        type=str,
        default=None,
        help="Path to configuration file (default: config/config.yaml)"
    )
    parser.add_argument(
        "--rebuild-index",
        action="store_true",
        help="Rebuild the vector store index from scratch"
    )
    parser.add_argument(
        "--query",
        type=str,
        default=None,
        help="Single query mode - ask a question and exit"
    )
    parser.add_argument(
        "--visualize",
        action="store_true",
        help="Generate workflow visualization and exit"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="workflow.png",
        help="Output path for workflow visualization (default: workflow.png)"
    )
    
    args = parser.parse_args()
    
    # Setup logger
    logger = setup_logger("main")
    
    try:
        # Initialize chatbot
        logger.info("Initializing HealthBizHub Chatbot...")
        chatbot = HealthBizHubChatbot(config_path=args.config)
        
        # Setup chatbot
        chatbot.setup(rebuild_index=args.rebuild_index)
        
        # Handle different modes
        if args.visualize:
            # Visualization mode
            logger.info(f"Generating workflow visualization: {args.output}")
            chatbot.visualize_workflow(args.output)
            print(f"\nWorkflow visualization saved to: {args.output}")
            return
        
        if args.query:
            # Single query mode
            logger.info(f"Processing query: {args.query}")
            response = chatbot.chat(args.query)
            print(f"\nQuestion: {args.query}")
            print(f"\nAnswer: {response}\n")
            return
        
        # Interactive chat mode
        chatbot.interactive_chat()
        
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
