"""
Query Classifier - Determines if a query needs entity cards or just text response
"""
import re
from typing import Dict


class QueryClassifier:
    """Classifies queries to determine if entity cards should be shown"""
    
    def __init__(self):
        """Initialize with keyword patterns"""
        # SPECIFIC action keywords that indicate user wants to SEE products
        self.show_product_keywords = [
            # Explicit show/find commands
            'show me', 'find me', 'recommend', 'suggest',
            'looking for', 'search for', 'browse',
            
            # Shopping/comparison intent
            'compare', 'which one', 'which product', 'which service',
            'options for', 'alternatives to',
            'best', 'top rated', 'top 5', 'top 10'
        ]
        
        # Words that suggest user is asking ABOUT products (but may not need cards)
        self.general_product_keywords = [
            'product', 'service', 'company', 'business',
            'provider', 'vendor', 'supplement', 'software',
            'tool', 'testing', 'lab', 'platform'
        ]
        
        # Keywords that indicate HIGH-LEVEL informational query (no cards)
        self.general_info_keywords = [
            'what is healthbizhub', 'about healthbizhub',
            'tell me about healthbizhub', 'explain healthbizhub',
            'what services', 'what categories', 'what types',
            'list of', 'overview of', 'history of'
        ]
        
        # Specific entity/product names (common ones users ask about)
        self.entity_indicators = [
            # Top Business Services
            'bioinsights', 'cerbo', 'practice better', 'hipaamate',
            'adoutreach', 'deltarev', 'delphi', 'closers.io',
            '90-minute books', 'scribe media', 'vidfluence',
            'greenspan consulting', 'knowewell',
            
            # Top Supplements/Products
            'fullscript', 'wellevate', 'bioniq', 'auro wellness',
            'biotics research', 'xymogen', 'neurobiologix',
            'vibrant wellness', 'purity coffee', 'dry farm wines',
            
            # Top Testing
            'genova diagnostics', 'diagnostic solutions',
            'vibrant wellness', 'cancer check labs',
            
            # Specific service/product types
            'ehr system', 'emr system', 'practice management',
            'ai powered', 'ai platform', 'healthcare platform',
            'patient portal', 'telehealth', 'marketing agency',
            'legal services', 'financial services'
        ]
    
    def should_show_cards(self, query: str) -> Dict[str, any]:
        """
        Determine if entity cards should be shown for this query
        
        Args:
            query: User's question
            
        Returns:
            Dictionary with decision and reasoning
        """
        query_lower = query.lower()
        
        # Check for HIGH-LEVEL general queries (no cards)
        for keyword in self.general_info_keywords:
            if keyword in query_lower:
                return {
                    'show_cards': False,
                    'confidence': 'high',
                    'reason': 'High-level informational query (no specific product)'
                }
        
        # Check if asking about SPECIFIC product/service/entity
        # "What is [specific thing]" should show cards
        has_specific_entity = any(
            entity in query_lower 
            for entity in self.entity_indicators
        )
        
        # Check if query is about a specific product/service (not HealthBizHub itself)
        is_specific_query = (
            ('what is' in query_lower or 'tell me about' in query_lower) 
            and 'healthbizhub' not in query_lower
            and len(query_lower.split()) > 3  # More than 3 words = specific
        )
        
        if has_specific_entity or is_specific_query:
            return {
                'show_cards': True,
                'confidence': 'high',
                'reason': 'Query about specific product/service'
            }
        
        # Check for EXPLICIT show/find commands
        show_matches = 0
        for keyword in self.show_product_keywords:
            if keyword in query_lower:
                show_matches += 1
        
        if show_matches >= 1:
            return {
                'show_cards': True,
                'confidence': 'high',
                'reason': 'Explicit request to show/find products'
            }
        
        # Check if user mentions product keywords WITHOUT asking to show
        # (Like "What are your services?" - answer but don't show cards)
        general_matches = sum(
            1 for keyword in self.general_product_keywords 
            if keyword in query_lower
        )
        
        # Only show cards if BOTH product keyword AND question suggests listing
        if general_matches > 0 and any(
            phrase in query_lower 
            for phrase in ['which', 'what are', 'what do you have', 'list']
        ):
            return {
                'show_cards': False,
                'confidence': 'medium',
                'reason': 'General product inquiry (needs text answer first)'
            }
        
        # Check if query mentions specific entities
        for entity in self.entity_indicators:
            if entity in query_lower:
                return {
                    'show_cards': True,
                    'confidence': 'medium',
                    'reason': 'Specific entity mentioned'
                }
        
        # Check for question patterns
        question_patterns = [
            r'(which|what)\s+(are|is)\s+the\s+(best|top|recommended)',
            r'can\s+you\s+(recommend|suggest|show)',
            r'where\s+can\s+i\s+(find|get|buy)',
            r'do\s+you\s+have\s+(any|some)',
        ]
        
        for pattern in question_patterns:
            if re.search(pattern, query_lower):
                return {
                    'show_cards': True,
                    'confidence': 'high',
                    'reason': 'Question pattern indicates product search'
                }
        
        # Default: Don't show cards for general queries
        return {
            'show_cards': False,
            'confidence': 'low',
            'reason': 'General query, no clear product/service intent'
        }
    
    def analyze_query(self, query: str) -> Dict[str, any]:
        """
        Full analysis of query with additional insights
        
        Args:
            query: User's question
            
        Returns:
            Dictionary with analysis results
        """
        result = self.should_show_cards(query)
        
        # Add query type classification
        query_lower = query.lower()
        
        if any(kw in query_lower for kw in ['what is', 'what are', 'explain']):
            result['query_type'] = 'informational'
        elif any(kw in query_lower for kw in ['show', 'find', 'recommend']):
            result['query_type'] = 'product_search'
        elif any(kw in query_lower for kw in ['how', 'why', 'when']):
            result['query_type'] = 'procedural'
        else:
            result['query_type'] = 'general'
        
        return result


# Convenience function
def classify_query(query: str) -> bool:
    """
    Quick function to check if cards should be shown
    
    Args:
        query: User's question
        
    Returns:
        True if cards should be shown, False otherwise
    """
    classifier = QueryClassifier()
    result = classifier.should_show_cards(query)
    return result['show_cards']
