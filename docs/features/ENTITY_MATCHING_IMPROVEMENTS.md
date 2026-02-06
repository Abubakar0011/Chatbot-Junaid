# Entity Matching Improvements - Dec 1, 2025

## Problem
Entity cards were showing irrelevant links/results that didn't match the user's query.

## Root Cause
- **Low threshold**: 0.6 similarity score was too permissive
- **Overly fuzzy matching**: Matching single words caused false positives
- **Broad category matching**: Adding all entities from a category without checking if user actually wanted category results

## Solutions Implemented

### 1. Increased Similarity Threshold
- **Old**: 0.6 (60% similarity)
- **New**: 0.8-0.85 (80-85% similarity)
- Result: Much stricter matching, fewer false positives

### 2. Multi-Word Entity Matching
- **New Logic**: For entities with 2+ words, require at least 2 words to match
- Example: "90-Minute Books" only matches if query contains both "90" or "minute" AND "books"
- Prevents matching on single generic words

### 3. Smart Category Detection
- **Old**: Matched any keyword to category (e.g., "test" → show all testing entities)
- **New**: Only show category results if query explicitly requests them
- Required indicators: "show", "find", "list", "what", "which", "recommend"
- Example:
  - ✅ "Show me supplements" → Shows supplement entities
  - ❌ "What test should I do?" → Doesn't show all testing entities
- Limits category results to top 10 to avoid overwhelming

### 4. Relevance Scoring
- **New**: Each match gets a relevance score
- Match types ranked:
  1. Exact name match: 1.0 (highest)
  2. Multi-word match: 0.7-0.9
  3. Fuzzy match: 0.8-0.85
  4. Category match: 0.6-0.7 (lowest)
- Results sorted by relevance score

### 5. Fuzzy Matching Restrictions
- Only applied to queries longer than 15 characters
- Only checks words longer than 4 characters
- Prevents spurious matches on short, generic queries

## Expected Improvements

### Before:
- User asks "What is EHR?" → Shows random entities with "health" or "record" in name
- User asks "How do I market my practice?" → Shows irrelevant supplement companies

### After:
- User asks "What is EHR?" → Only shows if specific EHR products are mentioned or if asking "show me EHR software"
- User asks "How do I market my practice?" → Only shows marketing-related entities if explicitly mentioned
- User asks "Tell me about Cerbo" → Shows only Cerbo (exact match)
- User asks "Show me supplements" → Shows supplement category (category query detected)

## Technical Details

### Files Modified:
1. **entity_matcher.py**: Complete rewrite of `find_entities()` method
2. **src/chatbot.py**: Updated threshold from 0.6 → 0.85

### Key Algorithm Changes:
```python
# Priority order:
1. Exact name match (case-insensitive substring)
2. Multi-word match (2+ words from entity name)
3. High-similarity fuzzy match (threshold 0.85, only for long queries)
4. Smart category match (only when explicitly requested + top 10 limit)
5. Sort all results by relevance score
```

## Testing Recommendations

Test these queries to verify improvements:

### Should Show Relevant Results:
- "Tell me about Cerbo EHR"
- "Show me supplements for wellness"
- "What testing services are available?"
- "Find EHR software"

### Should Show Few/No Entities:
- "What is functional medicine?" (general question)
- "How do I start a practice?" (general question)
- "Tell me about health insurance" (not in database)
- "What should I do?" (generic question)

### Should Show Category Results:
- "List all supplements"
- "Show me testing options"
- "What EHR systems do you have?"

## Future Enhancements (Optional)

1. **Semantic Matching**: Use embeddings for better understanding
2. **Context Awareness**: Use chat history to improve relevance
3. **User Feedback**: Allow users to rate entity relevance
4. **Dynamic Thresholds**: Adjust threshold based on query type

## Conclusion

The entity matching is now **much more precise** and will only show entities that are:
1. Explicitly mentioned by name
2. Part of a category the user is explicitly asking about
3. Highly similar (85%+) to words in longer queries

This should dramatically reduce irrelevant entity cards while preserving all legitimate matches.
