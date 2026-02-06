"""Fetch URLs from HealthBizHub API."""

import requests
import logging
from typing import List, Dict, Any
from src.utils.logger import setup_logger


class APIURLFetcher:
    """Fetches URLs from the HealthBizHub API."""
    
    def __init__(self, api_endpoint: str):
        """
        Initialize the API URL fetcher.
        
        Args:
            api_endpoint: The API endpoint to fetch URLs from
        """
        self.api_endpoint = api_endpoint
        self.logger = setup_logger(__name__)
    
    def fetch_urls(self, include_posts: bool = True) -> List[str]:
        """
        Fetch all URLs from the API.
        
        Args:
            include_posts: Whether to include data_posts URLs
        
        Returns:
            List of URLs from the API
        """
        try:
            self.logger.info(f"Fetching URLs from API: {self.api_endpoint}")
            response = requests.get(self.api_endpoint, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            # Parse the API response
            if data.get("status") == "success":
                data_section = data.get("data", {})
                
                # Get users_data URLs
                users_urls = data_section.get("users_data", {}).get("files", [])
                self.logger.info(f"  users_data: {len(users_urls)} URLs")
                
                all_urls = list(users_urls)
                
                # Get data_posts URLs if requested
                if include_posts:
                    posts_urls = data_section.get("data_posts", {}).get("files", [])
                    self.logger.info(f"  data_posts: {len(posts_urls)} URLs")
                    all_urls.extend(posts_urls)
                
                self.logger.info(f"✓ Total URLs fetched: {len(all_urls)}")
                return all_urls
            else:
                self.logger.error(f"API unsuccessful: {data.get('status')}")
                return []
                
        except requests.RequestException as e:
            self.logger.error(f"Error fetching URLs from API: {e}")
            return []
        except Exception as e:
            self.logger.error(f"Unexpected error fetching URLs: {e}")
            return []
    
    def get_api_metadata(self) -> Dict[str, Any]:
        """
        Get metadata from the API.
        
        Returns:
            Dictionary containing API metadata
        """
        try:
            response = requests.get(self.api_endpoint, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            data_section = data.get("data", {})
            users_count = data_section.get("users_data", {}).get("total_files", 0)
            posts_count = data_section.get("data_posts", {}).get("total_files", 0)
            
            return {
                "status": data.get("status"),
                "timestamp": data.get("timestamp"),
                "users_data_count": users_count,
                "data_posts_count": posts_count,
                "total_urls": users_count + posts_count,
            }
        except Exception as e:
            self.logger.error(f"Error fetching API metadata: {e}")
            return {}
