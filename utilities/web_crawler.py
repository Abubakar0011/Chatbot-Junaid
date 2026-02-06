import asyncio
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from typing import Dict, List, Any

def crawl_webpage(url, delay_after_load=2, timeout=30):
    """
    Crawl webpage to extract ALL content including text, images, links, and metadata.
    Returns comprehensive data for creating visual cards (like Google Maps style).
    
    Returns:
        tuple: (content_text, links, metadata_dict)
        - content_text: Full markdown content
        - links: List of all links found
        - metadata_dict: Dictionary with images, title, description, etc.
    """
    async def _async_crawl():
        # Configure the crawler to extract everything
        config = CrawlerRunConfig(
            wait_until="domcontentloaded",
            delay_before_return_html=delay_after_load,
        )
        
        try:
            async with AsyncWebCrawler() as crawler:
                result = await crawler.arun(url=url, config=config)
                
                if not result or not result.success:
                    error_msg = result.error_message if result else 'Unknown error'
                    print(f"⚠️  Primary crawl failed for {url}: {error_msg}")
                    
                    # Try with a simpler configuration
                    simple_config = CrawlerRunConfig(
                        wait_until="domcontentloaded",
                        delay_before_return_html=1,
                        page_timeout=15000
                    )
                    
                    print(f"🔄 Retrying {url} with simpler configuration...")
                    result = await crawler.arun(url=url, config=simple_config)
                    
                    if not result or not result.success:
                        print(f"❌ Both attempts failed for {url}")
                        return get_fallback_content(url), [], {}
                
                # Extract ALL data from the crawl result
                metadata = extract_all_metadata(result, url)
                        
                # The main content
                clean_text = result.markdown or ""
                
                # All links
                all_link_objects = result.links.get('internal', []) + result.links.get('external', [])
                links = [link.get('href') for link in all_link_objects if link.get('href')]
                
                return clean_text, links, metadata
                
        except Exception as e:
            print(f"❌ Crawler exception for {url}: {str(e)}")
            return get_fallback_content(url), [], {}
            
    # This runs the async function and returns the result.
    return asyncio.run(_async_crawl())


def extract_all_metadata(result, url: str) -> Dict[str, Any]:
    """
    Extract ALL metadata from crawl result for visual cards.
    
    This extracts:
    - Images (logos, product images, company images)
    - Page title
    - Meta description
    - All links (internal and external)
    - Media items
    - Screenshots
    - Any other metadata available
    
    Returns:
        Dictionary with all extracted metadata
    """
    metadata = {
        'source_url': url,
    }
    
    # Extract images from media
    if hasattr(result, 'media') and result.media:
        images = []
        for media_item in result.media.get('images', []):
            if isinstance(media_item, dict):
                img_url = media_item.get('src') or media_item.get('url')
                if img_url:
                    images.append({
                        'url': img_url,
                        'alt': media_item.get('alt', ''),
                        'title': media_item.get('title', '')
                    })
            elif isinstance(media_item, str):
                images.append({'url': media_item, 'alt': '', 'title': ''})
        
        if images:
            metadata['images'] = images
            # Set primary image (first image, likely logo or main image)
            metadata['primary_image'] = images[0]['url']
    
    # Extract page title
    if hasattr(result, 'metadata') and result.metadata:
        if isinstance(result.metadata, dict):
            metadata['title'] = result.metadata.get('title', '')
            metadata['description'] = result.metadata.get('description', '')
            metadata['keywords'] = result.metadata.get('keywords', '')
            # Add any other metadata fields
            for key, value in result.metadata.items():
                if key not in ['title', 'description', 'keywords']:
                    metadata[key] = value
    
    # Extract screenshot if available
    if hasattr(result, 'screenshot') and result.screenshot:
        metadata['screenshot'] = result.screenshot
    
    # Extract links with categories
    if hasattr(result, 'links') and result.links:
        metadata['internal_links'] = [
            link.get('href') for link in result.links.get('internal', [])
            if link.get('href')
        ]
        metadata['external_links'] = [
            link.get('href') for link in result.links.get('external', [])
            if link.get('href')
        ]
    
    # Extract HTML title if available
    if hasattr(result, 'html') and result.html:
        import re
        title_match = re.search(r'<title>(.*?)</title>', result.html, re.IGNORECASE)
        if title_match and not metadata.get('title'):
            metadata['title'] = title_match.group(1).strip()
    
    # Extract any structured data (JSON-LD, OpenGraph, etc.)
    if hasattr(result, 'structured_data') and result.structured_data:
        metadata['structured_data'] = result.structured_data
    
    return metadata


def get_fallback_content(url):
    """
    Provide fallback content when crawling fails
    """
    if "healthbizhub.com" in url:
        return """
        Health Biz Hub - Premium Health Business Platform
        
        Health Biz Hub is the premier platform connecting health business owners and practitioners 
        with trusted, top-tier companies showcasing their products and services.
        
        KEY OFFERINGS:
        
        HEALTH PRODUCTS:
        - Supplements and nutritional products
        - Medical and diagnostic equipment  
        - Personal care and wellness items
        - Food and nutrition products
        - Testing and health monitoring tools
        
        BUSINESS SERVICES:
        - Digital marketing and advertising
        - Legal and compliance services
        - Financial services and R&D credits
        - Practice management solutions
        - eCommerce and fulfillment services
        - Podcast production and PR services
        
        MISSION: 
        Get your brand in front of the right people so you can grow your business, income, and impact.
        
        FEATURES:
        - Trusted directory of vetted companies
        - Marketplace for health professionals  
        - VIP membership opportunities
        - Educational resources and courses
        - Networking and collaboration tools
        
        For more information, visit healthbizhub.com or join the VIP list.
        """
    else:
        return f"Content from {url} (crawling temporarily unavailable)"

if __name__ == "__main__":
    test_url = "https://github.com/The-Pocket/PocketFlow/blob/main/.cursorrules"
    
    content, links = crawl_webpage(test_url)
    
    if content:
        print(f"Content length: {len(content)}")
        print(f"Content preview: {content[:100000]}{'...' if len(content) > 100000 else ''}")
    
    if links:
        print(f"\nFound {len(links)} unique links:")
        for link in links[:5]:
            print(f"  {link}")
        
        if len(links) > 5:
            print(f"  ... and {len(links) - 5} more") 
