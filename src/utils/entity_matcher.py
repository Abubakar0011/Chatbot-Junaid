"""Entity matcher - matches user queries to entity cards."""

import json
import re
from pathlib import Path
from typing import List, Dict, Any, Optional
import logging


class EntityMatcher:
    """Matches user queries to relevant entity cards."""
    
    def __init__(self, entity_metadata_path: str = "data/entity_metadata.json"):
        """
        Initialize the entity matcher.
        
        Args:
            entity_metadata_path: Path to entity metadata JSON file
        """
        self.logger = logging.getLogger(__name__)
        self.entity_metadata_path = Path(entity_metadata_path)
        self.entities = {}
        self.entity_lookup = {}
        self.load_entities()
    
    def load_entities(self):
        """Load entity metadata from JSON file."""
        try:
            if not self.entity_metadata_path.exists():
                self.logger.warning(f"Entity metadata file not found: {self.entity_metadata_path}")
                return
            
            with open(self.entity_metadata_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.entities = data.get('entities', {})
            
            # Build lookup dictionary for faster matching
            for entity_id, entity_data in self.entities.items():
                name_lower = entity_data.get('name', '').lower()
                self.entity_lookup[name_lower] = entity_id
                
                # Add title as alternative
                title = entity_data.get('title', '')
                if title:
                    self.entity_lookup[title.lower()] = entity_id
            
            self.logger.info(f"Loaded {len(self.entities)} entities for matching")
        
        except Exception as e:
            self.logger.error(f"Error loading entity metadata: {e}")
    
    def match_entities(
        self, 
        query: str, 
        context: Optional[str] = None,
        max_results: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Match entities from user query and context.
        
        Args:
            query: User's question
            context: RAG context (retrieved documents)
            max_results: Maximum number of entities to return
            
        Returns:
            List of matched entity dictionaries with card data
        """
        if not self.entities:
            return []
        
        matched_entities = []
        matched_ids = set()
        
        # Combine query and context for matching
        full_text = query.lower()
        if context:
            full_text += " " + context.lower()
        
        # Method 1: Direct name matching (highest priority)
        for name_lower, entity_id in self.entity_lookup.items():
            if len(name_lower) > 2 and name_lower in full_text:
                if entity_id not in matched_ids:
                    entity = self.entities[entity_id]
                    matched_entities.append(self._format_entity_card(entity))
                    matched_ids.add(entity_id)
        
        # Method 2: Keyword matching in entity descriptions
        if len(matched_entities) < max_results:
            # Extract key terms from query
            query_terms = self._extract_key_terms(query)
            
            for entity_id, entity_data in self.entities.items():
                if entity_id in matched_ids:
                    continue
                
                # Check if query terms match entity description/category
                entity_text = " ".join([
                    entity_data.get('name', '').lower(),
                    entity_data.get('description', '').lower(),
                    entity_data.get('category', '').lower(),
                ])
                
                # Calculate match score
                match_score = sum(1 for term in query_terms if term in entity_text)
                
                if match_score > 0:
                    entity_card = self._format_entity_card(entity_data)
                    entity_card['match_score'] = match_score
                    matched_entities.append(entity_card)
                    matched_ids.add(entity_id)
        
        # Sort by match score (if available) and return top results
        matched_entities.sort(
            key=lambda x: x.get('match_score', 0), 
            reverse=True
        )
        
        return matched_entities[:max_results]
    
    def _extract_key_terms(self, query: str) -> List[str]:
        """Extract key terms from query for matching."""
        # Remove common words and punctuation
        stop_words = {
            'what', 'who', 'when', 'where', 'why', 'how', 'is', 'are', 'was',
            'were', 'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at',
            'to', 'for', 'of', 'with', 'by', 'from', 'about', 'me', 'you',
            'tell', 'show', 'find', 'give', 'can', 'could', 'would', 'should'
        }
        
        # Clean and tokenize
        query_lower = query.lower()
        query_lower = re.sub(r'[^\w\s]', ' ', query_lower)
        terms = query_lower.split()
        
        # Filter out stop words and short terms
        key_terms = [
            term for term in terms 
            if term not in stop_words and len(term) > 2
        ]
        
        return key_terms
    
    def _format_entity_card(self, entity_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Format entity data for display as a card.
        
        Args:
            entity_data: Raw entity data from metadata
            
        Returns:
            Formatted card dictionary
        """
        # Get primary image URL
        primary_image = entity_data.get('primary_image')
        if primary_image:
            # Convert to full URL
            if not primary_image.startswith('http'):
                primary_image = f"https://www.healthbizhub.com{primary_image}"
        
        # Format the card
        card = {
            'name': entity_data.get('name', 'Unknown'),
            'title': entity_data.get('title', ''),
            'description': entity_data.get('description', ''),
            'category': entity_data.get('category', 'other').title(),
            'url': entity_data.get('url', ''),
            'image': primary_image,
            'images': entity_data.get('images', []),
        }
        
        # Add category color
        category_colors = {
            'Services': '#4CAF50',
            'Supplements': '#FF9800',
            'Testing': '#2196F3',
            'Education': '#9C27B0',
            'Other': '#607D8B'
        }
        card['category_color'] = category_colors.get(
            card['category'], 
            '#607D8B'
        )
        
        return card
    
    def get_entity_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Get a specific entity by name.
        
        Args:
            name: Entity name
            
        Returns:
            Entity card or None if not found
        """
        entity_id = self.entity_lookup.get(name.lower())
        if entity_id and entity_id in self.entities:
            return self._format_entity_card(self.entities[entity_id])
        return None
    
    def get_entities_by_category(
        self, 
        category: str, 
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Get entities by category.
        
        Args:
            category: Category name
            limit: Maximum number of entities to return
            
        Returns:
            List of entity cards
        """
        category_lower = category.lower()
        matched = []
        
        for entity_data in self.entities.values():
            if entity_data.get('category', '').lower() == category_lower:
                matched.append(self._format_entity_card(entity_data))
                if len(matched) >= limit:
                    break
        
        return matched
    
    def search_entities(
        self, 
        search_term: str, 
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Search entities by term.
        
        Args:
            search_term: Search term
            limit: Maximum number of results
            
        Returns:
            List of matching entity cards
        """
        search_lower = search_term.lower()
        matched = []
        
        for entity_data in self.entities.values():
            # Search in name and description
            searchable_text = " ".join([
                entity_data.get('name', '').lower(),
                entity_data.get('description', '').lower(),
            ])
            
            if search_lower in searchable_text:
                matched.append(self._format_entity_card(entity_data))
                if len(matched) >= limit:
                    break
        
        return matched
