# Test Cases for Intelligent Card Display

## Test Scenario: Hierarchical Question Flow

### Test 1: General Info (No Cards)
```
Query: "What is HealthBizHub?"
Expected: Detailed answer about HealthBizHub
Cards: ❌ NO (high-level general info)
```

### Test 2: Service Listing (No Cards)
```
Query: "What services do they offer?"
Expected: List of main business services
Cards: ❌ NO (listing overview)
```

### Test 3: Specific Service (Show Cards)
```
Query: "What is AI powered healthcare platform?"
Expected: Detailed answer about AI healthcare platforms
Cards: ✅ YES (specific service - should show relevant products)
```

### Test 4: Category Listing (No Cards)
```
Query: "What categories do they work in?"
Expected: List of categories
Cards: ❌ NO (category listing)
```

### Test 5: Specific Product (Show Cards)
```
Query: "Tell me about Cerbo EHR"
Expected: Detailed info about Cerbo
Cards: ✅ YES (specific product mentioned)
```

### Test 6: Product Search (Show Cards)
```
Query: "Show me practice management software"
Expected: Info about practice management + cards
Cards: ✅ YES (explicit product search intent)
```

### Test 7: Product Search (Show Cards)
```
Query: "Find wellness supplements"
Expected: Info about supplements + cards
Cards: ✅ YES (explicit search intent)
```

## Key Logic Rules

1. **High-Level Questions → No Cards**
   - "What is HealthBizHub?"
   - "What services..."
   - "What categories..."
   - Only text answers

2. **Specific Products/Services → Show Cards**
   - "What is [specific service]?"
   - "Tell me about [product name]"
   - Shows relevant entity cards

3. **Search Intent → Show Cards**
   - "Show me..."
   - "Find..."
   - "Recommend..."
   - Always shows cards

## Implementation Details

### Classifier Logic:
1. Check if query is about HealthBizHub itself → No cards
2. Check if query is high-level listing → No cards
3. Check if query mentions specific entity → Show cards
4. Check if query is about specific product (not HBH) → Show cards
5. Check if query has search intent keywords → Show cards

### Entity Matching:
- Matches entities from BOTH question AND response
- Lower threshold (0.5) for better recall
- Ensures cards match what's actually discussed

### Response Quality:
- More lenient grader → fewer rewrites
- Faster responses on informational queries
- Cards only when contextually appropriate

## Expected User Experience

```
User: "What is HealthBizHub?"
Bot: [Detailed answer about HealthBizHub]
     [No cards shown]

User: "What services do they offer?"
Bot: [List of services: EHR, supplements, testing, etc.]
     [No cards shown]

User: "What is AI powered healthcare platform?"
Bot: [Detailed answer about AI healthcare platforms]
     [Cards showing: Cerbo, Practice Better, etc.]
     
User: "Tell me more about Cerbo"
Bot: [Detailed info about Cerbo]
     [Card showing: Cerbo with details]
```

## Testing Checklist

- [ ] Test general HealthBizHub query (no cards)
- [ ] Test service listing query (no cards)
- [ ] Test specific service query (show cards)
- [ ] Test category listing query (no cards)
- [ ] Test specific product query (show cards)
- [ ] Test search intent query (show cards)
- [ ] Verify response quality maintained
- [ ] Verify faster response times
- [ ] Check cards are relevant to discussion

## Success Criteria

✅ No cards on general/listing queries
✅ Cards appear when discussing specific products/services
✅ Cards are relevant to the answer provided
✅ Faster responses (less rewrites)
✅ Natural conversation flow (hierarchical)
