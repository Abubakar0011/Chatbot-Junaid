"""
API-based document loader for HealthBizHub.
Supports both API endpoints and web crawling fallback.
"""

import logging
import sys
from pathlib import Path
from typing import List, Dict, Optional, Any
from datetime import datetime

import requests
from langchain_core.documents import Document

# Add utilities to path
sys.path.append(str(Path(__file__).parent.parent.parent / "utilities"))

from src.utils.logger import setup_logger

try:
    from utilities.web_crawler import crawl_webpage
    HAS_CRAWLER = True
except ImportError:
    HAS_CRAWLER = False
    print("⚠️  Web crawler not available. Install crawl4ai: pip install crawl4ai")


class HealthBizHubAPILoader:
    """
    Loads data from HealthBizHub using:
    1. Direct API calls (if available)
    2. Web crawler (crawl4ai) as fallback
    """
    
    def __init__(self, api_base_url: Optional[str] = None, api_key: Optional[str] = None):
        """
        Initialize the API loader.
        
        Args:
            api_base_url: Base URL for API endpoints
            api_key: API authentication key (if required)
        """
        self.api_base_url = api_base_url or "https://api.healthbizhub.com"
        self.api_key = api_key
        self.logger = setup_logger(__name__)
        
        self.session = requests.Session()
        if self.api_key:
            self.session.headers.update({"Authorization": f"Bearer {api_key}"})
    
    def load_from_api(self, endpoint: str, params: Optional[Dict] = None) -> List[Document]:
        """
        Load data from API endpoint.
        
        Args:
            endpoint: API endpoint path (e.g., "/products", "/services")
            params: Query parameters
            
        Returns:
            List of Document objects
        """
        try:
            url = f"{self.api_base_url}{endpoint}"
            self.logger.info(f"Fetching from API: {url}")
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            documents = self._convert_api_response_to_documents(data, url)
            
            self.logger.info(f"Loaded {len(documents)} documents from API endpoint: {endpoint}")
            return documents
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f"API request failed for {endpoint}: {e}")
            return []
    
    def load_from_url(self, url: str, use_crawler: bool = True) -> List[Document]:
        """
        Load data from URL using web crawler.
        
        Args:
            url: URL to crawl
            use_crawler: Whether to use crawl4ai (True) or basic requests (False)
            
        Returns:
            List of Document objects
        """
        if use_crawler and HAS_CRAWLER:
            return self._crawl_with_crawl4ai(url)
        else:
            return self._crawl_with_requests(url)
    
    def _crawl_with_crawl4ai(self, url: str) -> List[Document]:
        """
        Crawl URL using crawl4ai for better content extraction.
        
        Args:
            url: URL to crawl
            
        Returns:
            List of Document objects
        """
        try:
            self.logger.info(f"Crawling with crawl4ai: {url}")
            content, links, metadata = crawl_webpage(url)
            
            # Build comprehensive metadata for visual cards
            doc_metadata = {
                "source": url,
                "timestamp": datetime.now().isoformat(),
                "loader": "crawl4ai",
                "links_found": len(links),
            }
            
            # Add all extracted metadata (images, title, description, etc.)
            # These will be used for visual cards later
            if metadata:
                # Store images as JSON string (will be parsed later for cards)
                if 'images' in metadata:
                    import json
                    doc_metadata['images_json'] = json.dumps(metadata['images'])
                    if 'primary_image' in metadata:
                        doc_metadata['primary_image'] = metadata['primary_image']
                
                # Store text metadata directly (simple types for ChromaDB)
                if 'title' in metadata:
                    doc_metadata['title'] = metadata['title']
                if 'description' in metadata:
                    doc_metadata['description'] = metadata['description']
                if 'keywords' in metadata:
                    doc_metadata['keywords'] = metadata['keywords']
                
                # Store links as comma-separated strings (not lists)
                if 'internal_links' in metadata and metadata['internal_links']:
                    doc_metadata['internal_links'] = ','.join(metadata['internal_links'][:5])
                if 'external_links' in metadata and metadata['external_links']:
                    doc_metadata['external_links'] = ','.join(metadata['external_links'][:5])
            
            # Create document with rich metadata
            doc = Document(
                page_content=content,
                metadata=doc_metadata
            )
            
            self.logger.info(f"Crawled {len(content)} characters from {url}")
            if metadata.get('images'):
                self.logger.info(f"  Found {len(metadata['images'])} images")
            if metadata.get('title'):
                self.logger.info(f"  Title: {metadata['title'][:50]}...")
            
            return [doc]
            
        except Exception as e:
            self.logger.error(f"Crawl4ai failed for {url}: {e}")
            # Fallback to basic requests
            return self._crawl_with_requests(url)
    
    def _crawl_with_requests(self, url: str) -> List[Document]:
        """
        Fallback crawling using basic requests + BeautifulSoup.
        
        Args:
            url: URL to crawl
            
        Returns:
            List of Document objects
        """
        try:
            from bs4 import BeautifulSoup
            
            self.logger.info(f"Crawling with requests: {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Remove script and style elements
            for element in soup(['script', 'style', 'nav', 'footer']):
                element.decompose()
            
            # Get text
            text = soup.get_text(separator='\n', strip=True)
            
            # Create document
            doc = Document(
                page_content=text,
                metadata={
                    "source": url,
                    "timestamp": datetime.now().isoformat(),
                    "loader": "requests",
                }
            )
            
            self.logger.info(f"Crawled {len(text)} characters from {url}")
            return [doc]
            
        except Exception as e:
            self.logger.error(f"Request failed for {url}: {e}")
            return []
    
    def load_all_pages(
        self, 
        urls: List[str], 
        follow_links: bool = False,
        max_pages: int = 100,
        max_depth: int = 1
    ) -> List[Document]:
        """
        Load all pages from a list of URLs with depth control.
        
        Args:
            urls: List of seed URLs
            follow_links: Whether to follow discovered links
            max_pages: Maximum number of pages to crawl
            max_depth: Maximum depth (0=only seed URLs, 1=seed+their links, etc.)
            
        Returns:
            List of all documents
        """
        all_documents = []
        crawled_urls = set()
        
        # Track URLs with their depth: (url, depth)
        to_crawl = [(url, 0) for url in urls]
        
        self.logger.info(
            f"Starting crawl: {len(urls)} seed URLs, "
            f"max_depth={max_depth}, max_pages={max_pages}"
        )
        
        page_count = 0
        depth_stats = {}  # Track pages per depth level
        
        while to_crawl and page_count < max_pages:
            url, current_depth = to_crawl.pop(0)
            
            # Skip if already crawled or depth exceeded
            if url in crawled_urls or current_depth > max_depth:
                continue
            
            crawled_urls.add(url)
            page_count += 1
            
            # Track depth statistics
            depth_stats[current_depth] = depth_stats.get(current_depth, 0) + 1
            
            # Progress logging every 10 pages
            if page_count % 10 == 0:
                self.logger.info(
                    f"Progress: {page_count}/{max_pages} pages | "
                    f"Depth {current_depth} | Queue: {len(to_crawl)}"
                )
            
            # Load the page
            documents = self.load_from_url(url)
            all_documents.extend(documents)
            
            # Follow links if enabled and within depth limit
            if follow_links and documents and current_depth < max_depth:
                links = documents[0].metadata.get('related_links', [])
                new_links = [
                    (link, current_depth + 1)
                    for link in links 
                    if link not in crawled_urls and self._is_allowed_url(link)
                ]
                to_crawl.extend(new_links)
                
                if new_links:
                    self.logger.debug(
                        f"Added {len(new_links)} links at depth {current_depth + 1}"
                    )
        
        # Log summary
        self.logger.info("=" * 60)
        self.logger.info(f"✓ Crawl Complete!")
        self.logger.info(f"  Total Pages: {page_count}")
        self.logger.info(f"  Total Documents: {len(all_documents)}")
        self.logger.info(f"  Depth Distribution:")
        for depth in sorted(depth_stats.keys()):
            self.logger.info(f"    Depth {depth}: {depth_stats[depth]} pages")
        self.logger.info("=" * 60)
        
        return all_documents
    
    def _convert_api_response_to_documents(
        self, 
        data: Any, 
        source_url: str
    ) -> List[Document]:
        """
        Convert API response to Document objects.
        
        Args:
            data: API response data (dict or list)
            source_url: Source URL for metadata
            
        Returns:
            List of Document objects
        """
        documents = []
        
        # Handle list of items (e.g., products, services)
        if isinstance(data, list):
            for item in data:
                doc = self._create_document_from_item(item, source_url)
                if doc:
                    documents.append(doc)
        
        # Handle single item or structured response
        elif isinstance(data, dict):
            # Check if it's a paginated response
            if 'results' in data or 'items' in data or 'data' in data:
                items = data.get('results') or data.get('items') or data.get('data', [])
                for item in items:
                    doc = self._create_document_from_item(item, source_url)
                    if doc:
                        documents.append(doc)
            else:
                # Single item response
                doc = self._create_document_from_item(data, source_url)
                if doc:
                    documents.append(doc)
        
        return documents
    
    def _create_document_from_item(self, item: Dict, source_url: str) -> Optional[Document]:
        """
        Create a Document from a single API item.
        
        Args:
            item: Item data from API
            source_url: Source URL
            
        Returns:
            Document object or None
        """
        try:
            # Extract text content from item
            content_parts = []
            
            # Common fields to extract
            for field in ['title', 'name', 'description', 'content', 'summary', 'body']:
                if field in item and item[field]:
                    content_parts.append(f"{field.title()}: {item[field]}")
            
            # Add category/type info
            for field in ['category', 'type', 'specialty', 'tags']:
                if field in item and item[field]:
                    value = item[field]
                    if isinstance(value, list):
                        value = ', '.join(str(v) for v in value)
                    content_parts.append(f"{field.title()}: {value}")
            
            if not content_parts:
                return None
            
            content = '\n\n'.join(content_parts)
            
            # Create metadata
            metadata = {
                "source": source_url,
                "timestamp": datetime.now().isoformat(),
                "loader": "api",
                **{k: v for k, v in item.items() if k not in ['title', 'name', 'description', 'content', 'summary', 'body']}
            }
            
            return Document(page_content=content, metadata=metadata)
            
        except Exception as e:
            self.logger.error(f"Failed to create document from item: {e}")
            return None
    
    def _is_allowed_url(self, url: str) -> bool:
        """
        Check if URL should be crawled.
        
        Args:
            url: URL to check
            
        Returns:
            True if URL is allowed
        """
        allowed_domains = ['healthbizhub.com']
        return any(domain in url for domain in allowed_domains)
