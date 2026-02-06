"""
Entity Matcher - Detects entities mentioned in user questions
Matches entity names from the database with user queries
"""
import json
from pathlib import Path
from typing import List, Dict, Set
from difflib import SequenceMatcher


class EntityMatcher:
    """Matches entities from user questions using fuzzy matching"""
    
    def __init__(self, entity_data_path: str = "data/entity_lookup.json"):
        """Initialize with entity lookup data"""
        self.entity_data_path = Path(entity_data_path)
        self.entities = {}
        self.entity_names_lower = {}
        self.load_entities()
        
    def load_entities(self):
        """Load entity lookup data"""
        try:
            with open(self.entity_data_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Data is directly the entities dict, not wrapped
                if isinstance(data, dict) and 'entities' in data:
                    self.entities = data['entities']
                else:
                    self.entities = data
                
            # Create lowercase mapping for case-insensitive matching
            self.entity_names_lower = {
                entity['name'].lower(): entity_id 
                for entity_id, entity in self.entities.items() 
                if 'name' in entity
            }
            
            print(f"✅ Loaded {len(self.entities)} entities for matching")
            
        except Exception as e:
            print(f"⚠️  Error loading entities: {e}")
            self.entities = {}
            self.entity_names_lower = {}
    
    def similarity_score(self, a: str, b: str) -> float:
        """Calculate similarity between two strings (0-1)"""
        return SequenceMatcher(None, a.lower(), b.lower()).ratio()
    
    def find_entities(self, query: str, threshold: float = 0.6) -> List[Dict]:
        """
        Find entities mentioned in the query
        
        Args:
            query: User's question or message
            threshold: Minimum similarity score (0-1) for fuzzy matching
            
        Returns:
            List of matched entity dictionaries
        """
        if not query or not self.entities:
            return []
        
        query_lower = query.lower()
        matched_entities = []
        seen_ids = set()
        
        # 1. Exact name matching (case-insensitive)
        for entity_name_lower, entity_id in self.entity_names_lower.items():
            if entity_name_lower in query_lower:
                if entity_id not in seen_ids:
                    matched_entities.append(self.entities[entity_id])
                    seen_ids.add(entity_id)
        
        # 2. Fuzzy matching for partial names
        words = query_lower.split()
        for entity_id, entity in self.entities.items():
            if entity_id in seen_ids:
                continue
                
            entity_name_lower = entity['name'].lower()
            
            # Check if any word in query matches entity name with fuzzy matching
            for word in words:
                if len(word) > 3:  # Only check words longer than 3 chars
                    score = self.similarity_score(word, entity_name_lower)
                    if score >= threshold:
                        matched_entities.append(entity)
                        seen_ids.add(entity_id)
                        break
            
            # Check if entity name words appear in query
            entity_words = entity_name_lower.split()
            for entity_word in entity_words:
                if len(entity_word) > 3 and entity_word in query_lower:
                    if entity_id not in seen_ids:
                        matched_entities.append(entity)
                        seen_ids.add(entity_id)
                        break
        
        # 3. Hierarchical matching (specialty, subcategory, tags)
        specialty_keywords = {
            # AI & Technology
            'ai': 'ai-technology',
            'artificial intelligence': 'ai-technology',
            'ai platform': 'ai-technology',
            'ai powered': 'ai-technology',
            
            # Practice Management
            'ehr': 'practice-management',
            'emr': 'practice-management',
            'practice management': 'practice-management',
            'patient portal': 'practice-management',
            
            # Supplements
            'supplement': 'supplements',
            'vitamin': 'supplements',
            'probiotic': 'supplements',
            
            # Testing
            'test': 'testing',
            'lab': 'testing',
            'testing': 'testing',
            'diagnostic': 'testing',
            
            # Marketing
            'marketing': 'marketing',
            'advertising': 'marketing',
            'seo': 'marketing',
            
            # Financial
            'financial': 'financial-services',
            'accounting': 'financial-services',
            
            # Legal
            'legal': 'legal-compliance',
            'compliance': 'legal-compliance',
            'hipaa': 'legal-compliance'
        }
        
        # Match by specialty
        for keyword, specialty in specialty_keywords.items():
            if keyword in query_lower:
                for entity_id, entity in self.entities.items():
                    if entity_id not in seen_ids and entity.get('specialty') == specialty:
                        matched_entities.append(entity)
                        seen_ids.add(entity_id)
        
        # 4. Tag-based matching (search within tags array)
        for entity_id, entity in self.entities.items():
            if entity_id not in seen_ids:
                tags = entity.get('tags', [])
                for tag in tags:
                    if tag.lower() in query_lower:
                        matched_entities.append(entity)
                        seen_ids.add(entity_id)
                        break
        
        return matched_entities
    
    def get_entity_by_id(self, entity_id: str) -> Dict:
        """Get a specific entity by ID"""
        return self.entities.get(entity_id, {})
    
    def get_entities_by_category(self, category: str) -> List[Dict]:
        """Get all entities in a category"""
        return [
            entity for entity in self.entities.values()
            if entity.get('category') == category.lower()
        ]
    
    def get_entities_by_specialty(self, specialty: str) -> List[Dict]:
        """Get all entities in a specialty"""
        return [
            entity for entity in self.entities.values()
            if entity.get('specialty') == specialty.lower()
        ]
    
    def get_entities_by_subcategory(self, subcategory: str) -> List[Dict]:
        """Get all entities in a subcategory"""
        return [
            entity for entity in self.entities.values()
            if entity.get('subcategory') == subcategory.lower()
        ]
    
    def search_by_hierarchy(self, category: str = None, specialty: str = None, subcategory: str = None) -> List[Dict]:
        """
        Search entities by hierarchical filters
        
        Args:
            category: Main category (affiliate-products, business-services, etc.)
            specialty: Specialty within category
            subcategory: Subcategory within specialty
            
        Returns:
            List of matching entities
        """
        results = list(self.entities.values())
        
        if category:
            results = [e for e in results if e.get('category') == category.lower()]
        if specialty:
            results = [e for e in results if e.get('specialty') == specialty.lower()]
        if subcategory:
            results = [e for e in results if e.get('subcategory') == subcategory.lower()]
        
        return results
    
    def search_entities(self, query: str) -> List[Dict]:
        """Alias for find_entities for consistency with API"""
        return self.find_entities(query)


# Convenience function for easy import
def match_entities(query: str, threshold: float = 0.6) -> List[Dict]:
    """
    Quick function to match entities from a query
    
    Args:
        query: User's question
        threshold: Similarity threshold (0-1)
        
    Returns:
        List of matched entities
    """
    matcher = EntityMatcher()
    return matcher.find_entities(query, threshold)


# Test the matcher
if __name__ == "__main__":
    print("🧪 Testing Entity Matcher\n")
    print("=" * 70)
    
    matcher = EntityMatcher()
    
    test_queries = [
        "Tell me about Cerbo",
        "What is Practice Better?",
        "I need EHR software",
        "Show me supplements",
        "What testing services do you have?",
        "Do you have any courses?",
        "serbo ehr",  # Test fuzzy matching
    ]
    
    for query in test_queries:
        print(f"\n💬 Query: \"{query}\"")
        entities = matcher.find_entities(query)
        
        if entities:
            print(f"   ✅ Found {len(entities)} entity(ies):")
            for entity in entities[:3]:  # Show first 3
                print(f"      • {entity['name']} ({entity['category']})")
        else:
            print("   ❌ No entities found")
    
    print("\n" + "=" * 70)
    print("✅ Entity Matcher test complete!")
