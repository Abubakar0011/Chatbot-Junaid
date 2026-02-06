"""
Categorize entities using the taxonomy structure from taxonomy_structure.json
"""
import json
from fuzzywuzzy import fuzz
import re

def load_data():
    """Load entity lookup and taxonomy structure"""
    with open('data/entity_lookup.json', 'r') as f:
        entities = json.load(f)
    
    with open('data/taxonomy_structure.json', 'r') as f:
        taxonomy = json.load(f)
    
    return entities, taxonomy

def build_product_lookup(taxonomy):
    """Create reverse lookup: product name -> category info"""
    product_lookup = {}
    
    for cat_id, cat_data in taxonomy['structure'].items():
        for spec_id, spec_data in cat_data['specialties'].items():
            for subcat_id, subcat_data in spec_data['subcategories'].items():
                for product in subcat_data['products']:
                    product_lookup[product.lower()] = {
                        'category': cat_id,
                        'category_name': cat_data['name'],
                        'specialty': spec_id,
                        'specialty_name': spec_data['name'],
                        'subcategory': subcat_id,
                        'subcategory_name': subcat_data['name']
                    }
    
    return product_lookup

def find_category(entity_name, product_lookup):
    """Find best matching category for entity"""
    entity_lower = entity_name.lower()
    
    # Clean entity name: remove section suffixes and common business terms
    cleaned_entity = entity_lower
    cleaned_entity = re.sub(r'\s*-\s*(business services|affiliate products|health biz buz|promotional offers)$', '', cleaned_entity, flags=re.IGNORECASE)
    cleaned_entity = re.sub(r'\s+(llc|inc|inc\.|limited|ltd|corp|corporation)$', '', cleaned_entity, flags=re.IGNORECASE)
    cleaned_entity = cleaned_entity.strip()
    
    # Try exact match first with cleaned name
    if cleaned_entity in product_lookup:
        return product_lookup[cleaned_entity], 100
    
    # Try fuzzy matching
    best_match = None
    best_score = 0
    
    for product_name, category_info in product_lookup.items():
        # Clean product name too
        cleaned_product = re.sub(r'\s+(llc|inc|inc\.|limited|ltd|corp|corporation)$', '', product_name, flags=re.IGNORECASE)
        cleaned_product = cleaned_product.strip()
        
        # Calculate similarity
        score = fuzz.ratio(cleaned_entity, cleaned_product)
        
        # Also try partial ratio for cases where one name is much longer
        partial_score = fuzz.partial_ratio(cleaned_entity, cleaned_product)
        final_score = max(score, partial_score)
        
        if final_score > best_score:
            best_score = final_score
            best_match = category_info
    
    # Return match if confidence is high enough (lowered to 80 for better recall)
    if best_score >= 80:
        return best_match, best_score
    
    return None, 0

def categorize_entities():
    """Main function to categorize all entities"""
    print("\n" + "="*70)
    print("🏗️  ENTITY CATEGORIZATION STARTING")
    print("="*70)
    
    # Load data
    print("\n📂 Loading data...")
    entities, taxonomy = load_data()
    print(f"   ✅ Loaded {len(entities)} entities")
    print(f"   ✅ Loaded taxonomy structure")
    
    # Build product lookup
    print("\n🔍 Building product lookup...")
    product_lookup = build_product_lookup(taxonomy)
    print(f"   ✅ Indexed {len(product_lookup)} products from taxonomy")
    
    # Update entities
    print("\n🔄 Categorizing entities...")
    updated_count = 0
    not_found = []
    match_scores = []
    
    for entity_id, entity_data in entities.items():
        entity_name = entity_data.get('name', '')
        
        # Find category
        category_info, score = find_category(entity_name, product_lookup)
        
        if category_info:
            # Update entity with hierarchical categories
            entity_data['category'] = category_info['category']
            entity_data['specialty'] = category_info['specialty']
            entity_data['subcategory'] = category_info['subcategory']
            entity_data['tags'] = [
                category_info['category_name'],
                category_info['specialty_name'],
                category_info['subcategory_name']
            ]
            updated_count += 1
            match_scores.append(score)
        else:
            not_found.append(entity_name)
    
    # Save updated entity lookup
    print("\n💾 Saving updated entities...")
    with open('data/entity_lookup_updated.json', 'w') as f:
        json.dump(entities, f, indent=2)
    
    print("\n" + "="*70)
    print("✅ ENTITY CATEGORIZATION COMPLETE")
    print("="*70)
    print(f"\n📊 Results:")
    print(f"   • Total entities: {len(entities)}")
    print(f"   • Successfully categorized: {updated_count} ({updated_count/len(entities)*100:.1f}%)")
    print(f"   • Not found in taxonomy: {len(not_found)} ({len(not_found)/len(entities)*100:.1f}%)")
    
    if match_scores:
        avg_score = sum(match_scores) / len(match_scores)
        print(f"   • Average match confidence: {avg_score:.1f}%")
    
    if not_found:
        print(f"\n⚠️  Entities not found (will keep existing categories):")
        for name in not_found[:20]:  # Show first 20
            print(f"   • {name}")
        if len(not_found) > 20:
            print(f"   ... and {len(not_found) - 20} more")
    
    print(f"\n💾 Saved to: data/entity_lookup_updated.json")
    print("="*70)
    
    # Show sample of updated entities
    print("\n📋 Sample Updated Entities:")
    sample_count = 0
    for entity_id, entity_data in entities.items():
        if 'specialty' in entity_data:
            print(f"\n   📦 {entity_data['name']}")
            print(f"      └─ Category: {entity_data.get('category', 'N/A')}")
            print(f"      └─ Specialty: {entity_data.get('specialty', 'N/A')}")
            print(f"      └─ Subcategory: {entity_data.get('subcategory', 'N/A')}")
            print(f"      └─ Tags: {', '.join(entity_data.get('tags', []))}")
            sample_count += 1
            if sample_count >= 5:
                break
    
    print("\n✅ Done! Review the updated file and replace entity_lookup.json when ready.")
    print("="*70 + "\n")

if __name__ == "__main__":
    categorize_entities()
