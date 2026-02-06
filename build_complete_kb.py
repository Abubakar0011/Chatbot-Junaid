#!/usr/bin/env python3
"""
Build Complete Knowledge Base from HealthBizHub API

This script:
1. Fetches all URLs from the HealthBizHub API
2. Merges them with existing URLs from config
3. Crawls all pages using crawl4ai (with depth control)
4. Chunks the content
5. Generates embeddings using HuggingFace
6. Stores everything in ChromaDB
"""

import os
import sys
import time
from typing import List, Set
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.utils.config import Config
from src.utils.logger import setup_logger
from src.retrievers.api_url_fetcher import APIURLFetcher
from src.retrievers.vector_retriever import VectorRetriever
from src.embeddings.embedding_manager import EmbeddingManager


class KnowledgeBaseBuilder:
    """Builds complete knowledge base from API and config URLs."""
    
    def __init__(self):
        """Initialize the knowledge base builder."""
        self.logger = setup_logger(__name__)
        self.config = Config()
        self.start_time = None
        
    def fetch_all_urls(self) -> List[str]:
        """
        Fetch URLs from API and merge with config URLs.
        
        Returns:
            Combined list of unique URLs
        """
        all_urls = set()
        
        # Get API endpoint from config
        api_endpoint = self.config.get("data_sources.api_endpoint")
        
        if api_endpoint:
            self.logger.info("=" * 80)
            self.logger.info("STEP 1: Fetching URLs from API")
            self.logger.info("=" * 80)
            
            fetcher = APIURLFetcher(api_endpoint)
            
            # Get metadata first
            metadata = fetcher.get_api_metadata()
            if metadata:
                self.logger.info(f"API Status: {metadata.get('status')}")
                self.logger.info(f"Timestamp: {metadata.get('timestamp')}")
                self.logger.info(f"users_data: {metadata.get('users_data_count')} URLs")
                self.logger.info(f"data_posts: {metadata.get('data_posts_count')} URLs")
                self.logger.info(f"Total Available: {metadata.get('total_urls')} URLs")
            
            # Fetch URLs (with or without posts)
            include_posts = self.config.get("data_sources.include_posts", True)
            api_urls = fetcher.fetch_urls(include_posts=include_posts)
            self.logger.info(f"✓ Fetched {len(api_urls)} URLs from API")
            all_urls.update(api_urls)
        else:
            self.logger.warning("No API endpoint configured")
        
        # Get URLs from config
        config_urls = self.config.get("data_sources.urls", [])
        self.logger.info(f"✓ Found {len(config_urls)} URLs in config")
        all_urls.update(config_urls)
        
        # Convert to sorted list
        final_urls = sorted(list(all_urls))
        
        self.logger.info("=" * 80)
        self.logger.info(f"TOTAL UNIQUE URLs: {len(final_urls)}")
        self.logger.info("=" * 80)
        
        # Show sample URLs
        self.logger.info("\nSample URLs (first 10):")
        for i, url in enumerate(final_urls[:10], 1):
            self.logger.info(f"  {i}. {url}")
        if len(final_urls) > 10:
            self.logger.info(f"  ... and {len(final_urls) - 10} more")
        
        return final_urls
    
    def build_knowledge_base(self, urls: List[str]) -> bool:
        """
        Build the knowledge base from URLs.
        
        Args:
            urls: List of URLs to crawl
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info("\n" + "=" * 80)
            self.logger.info("STEP 2: Initializing Components")
            self.logger.info("=" * 80)
            
            # Initialize embedding manager
            embedding_manager = EmbeddingManager(self.config)
            
            # Initialize vector retriever
            vector_retriever = VectorRetriever(
                config=self.config,
                embedding_manager=embedding_manager
            )
            
            # Get crawler settings
            max_depth = self.config.get("crawler.max_depth", 1)
            max_pages = self.config.get("crawler.max_pages", 500)
            
            self.logger.info(f"✓ Crawler Settings:")
            self.logger.info(f"  - Max Depth: {max_depth}")
            self.logger.info(f"  - Max Pages: {max_pages}")
            self.logger.info(f"  - Follow Links: {self.config.get('crawler.follow_links', True)}")
            
            self.logger.info("\n" + "=" * 80)
            self.logger.info("STEP 3: Crawling and Processing Pages")
            self.logger.info("=" * 80)
            self.logger.info(f"Starting to crawl {len(urls)} URLs...")
            self.logger.info("This may take 20-30 minutes with depth=1...")
            self.logger.info("=" * 80)
            
            # Check for cached documents
            cache_file = Path("data/crawled_documents_cache.pkl")
            documents = None
            
            if cache_file.exists():
                self.logger.info("📦 Found cached crawled documents!")
                response = input("Use cached documents? (yes/no): ").lower().strip()
                if response in ['yes', 'y']:
                    import pickle
                    with open(cache_file, 'rb') as f:
                        documents = pickle.load(f)
                    self.logger.info(f"✓ Loaded {len(documents)} documents from cache")
            
            # If no cache or user declined, crawl fresh
            if not documents:
                # Load documents from URLs
                documents = vector_retriever.load_documents_from_urls(
                    urls,
                    use_api_loader=True
                )
                
                if not documents:
                    self.logger.error("❌ No documents loaded!")
                    return False
                
                self.logger.info(f"✓ Loaded {len(documents)} documents")
                
                # Save to cache for future use
                self.logger.info("💾 Saving documents to cache...")
                import pickle
                cache_file.parent.mkdir(parents=True, exist_ok=True)
                with open(cache_file, 'wb') as f:
                    pickle.dump(documents, f)
                self.logger.info(f"✓ Cached to {cache_file}")
            
            self.logger.info("\n" + "=" * 80)
            self.logger.info("STEP 4: Creating Vector Store")
            self.logger.info("=" * 80)
            
            # Create vector store
            vector_store = vector_retriever.create_vector_store(documents)
            
            if vector_store:
                self.logger.info("✓ Vector store created successfully!")
                return True
            else:
                self.logger.error("❌ Failed to create vector store")
                return False
                
        except Exception as e:
            self.logger.error(f"❌ Error building knowledge base: {e}", exc_info=True)
            return False
    
    def test_system(self):
        """Test the system with sample queries."""
        try:
            self.logger.info("\n" + "=" * 80)
            self.logger.info("STEP 5: Testing System")
            self.logger.info("=" * 80)
            
            from src.chatbot import HealthBizHubChatbot
            
            chatbot = HealthBizHubChatbot()
            chatbot.setup(rebuild_index=False)
            
            # Test queries
            test_queries = [
                "What affiliate products are available?",
                "Tell me about health business services",
                "What products does InBody offer?"
            ]
            
            self.logger.info("\nRunning test queries...\n")
            
            for i, query in enumerate(test_queries, 1):
                self.logger.info(f"\n{'='*60}")
                self.logger.info(f"Test Query {i}: {query}")
                self.logger.info('='*60)
                
                try:
                    response = chatbot.chat(query)
                    self.logger.info(f"Response: {response[:200]}...")
                except Exception as e:
                    self.logger.error(f"Error with test query: {e}")
            
            self.logger.info("\n✓ System testing complete!")
            
        except Exception as e:
            self.logger.error(f"Error testing system: {e}", exc_info=True)
    
    def run(self):
        """Run the complete build process."""
        self.start_time = time.time()
        
        print("\n" + "╔" + "═" * 78 + "╗")
        print("║" + " " * 20 + "HEALTHBIZHUB KNOWLEDGE BASE BUILDER" + " " * 23 + "║")
        print("╚" + "═" * 78 + "╝\n")
        
        try:
            # Step 1: Fetch all URLs
            urls = self.fetch_all_urls()
            
            if not urls:
                self.logger.error("❌ No URLs to process!")
                return False
            
            # Show build settings
            print("\n" + "=" * 80)
            print(f"Ready to crawl {len(urls)} URLs with the following settings:")
            print(f"  • Max Depth: {self.config.get('crawler.max_depth', 1)}")
            print(f"  • Max Pages: {self.config.get('crawler.max_pages', 500)}")
            print(f"  • Embeddings: HuggingFace ({self.config.get('embeddings.model')})")
            print("=" * 80)
            print("\nProceeding with build...")
            
            # Step 2-4: Build knowledge base
            success = self.build_knowledge_base(urls)
            
            if not success:
                self.logger.error("❌ Build failed!")
                return False
            
            # Step 5: Test system
            self.test_system()
            
            # Show summary
            elapsed_time = time.time() - self.start_time
            minutes = int(elapsed_time // 60)
            seconds = int(elapsed_time % 60)
            
            print("\n" + "╔" + "═" * 78 + "╗")
            print("║" + " " * 30 + "BUILD COMPLETE!" + " " * 33 + "║")
            print("╚" + "═" * 78 + "╝")
            print(f"\n✓ Total Time: {minutes} minutes {seconds} seconds")
            print(f"✓ URLs Processed: {len(urls)}")
            print(f"✓ Vector Database: ./data/vector_db/")
            print("\n" + "=" * 80)
            print("You can now run the chatbot:")
            print("  python run.py")
            print("=" * 80 + "\n")
            
            return True
            
        except KeyboardInterrupt:
            self.logger.info("\n\n❌ Build interrupted by user")
            return False
        except Exception as e:
            self.logger.error(f"❌ Unexpected error: {e}", exc_info=True)
            return False


def main():
    """Main entry point."""
    builder = KnowledgeBaseBuilder()
    success = builder.run()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
