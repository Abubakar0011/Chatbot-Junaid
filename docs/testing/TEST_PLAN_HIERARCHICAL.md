# 🧪 Test Plan - Hierarchical Entity Structure
**Date:** December 7, 2025  
**Status:** Testing in Progress  
**URL:** http://localhost:8501

---

## 🎯 Testing Objectives

1. ✅ Verify hierarchical categorization works correctly
2. ✅ Confirm cards show only for specific product queries
3. ✅ Check entity descriptions are real and unique
4. ✅ Validate specialty-based filtering
5. ✅ Test tag-based search functionality

---

## 📋 Test Cases

### **Group 1: General Queries (NO CARDS Expected)**

These queries should answer without showing entity cards:

| # | Query | Expected Behavior |
|---|-------|-------------------|
| 1 | "What is HealthBizHub?" | ❌ No cards - General info response |
| 2 | "What services do you offer?" | ❌ No cards - List categories in text |
| 3 | "Tell me about your business" | ❌ No cards - Company info response |
| 4 | "How can you help me?" | ❌ No cards - General help response |
| 5 | "What categories do you work in?" | ❌ No cards - List categories only |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 2: Category-Level Queries (NO CARDS Expected)**

These ask about categories but should answer first without cards:

| # | Query | Expected Behavior |
|---|-------|-------------------|
| 6 | "What business services do you have?" | ❌ No cards - Answer first, then maybe suggest "show me" |
| 7 | "Tell me about your affiliate products" | ❌ No cards - Explain categories |
| 8 | "Do you work with supplements?" | ❌ No cards - Yes/no answer + explanation |
| 9 | "What kind of testing services?" | ❌ No cards - Describe testing categories |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 3: Specific Product Queries (SHOW CARDS Expected)**

These ask about specific products - should show cards:

| # | Query | Expected Behavior | Hierarchy Check |
|---|-------|-------------------|-----------------|
| 10 | "What is Bioinsights?" | ✅ Show card | Business Services → AI & Technology → AI-Powered Platforms |
| 11 | "Tell me about Cerbo" | ✅ Show card | Business Services → Practice Management → EHR Systems |
| 12 | "What is Practice Better?" | ✅ Show card | Business Services → Practice Management → Client Management |
| 13 | "Tell me about Bioniq" | ✅ Show card | Affiliate Products → Supplements → Specialty Supplements |
| 14 | "What is Cancer Check Labs?" | ✅ Show card | Affiliate Products → Testing → Cancer Screening |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 4: Explicit "Show Me" Commands (SHOW CARDS Expected)**

Direct requests to see products:

| # | Query | Expected Behavior | Cards Expected |
|---|-------|-------------------|----------------|
| 15 | "Show me AI platforms" | ✅ Show cards | Entities with specialty="ai-technology" |
| 16 | "Find practice management software" | ✅ Show cards | Entities with specialty="practice-management" |
| 17 | "Show me supplements" | ✅ Show cards | Entities with specialty="supplements" |
| 18 | "Find testing services" | ✅ Show cards | Entities with specialty="testing" |
| 19 | "Recommend EHR systems" | ✅ Show cards | Entities with subcategory="ehr-systems" |
| 20 | "Show me marketing agencies" | ✅ Show cards | Entities with specialty="marketing" |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 5: Specialty-Based Queries (SHOW CARDS Expected)**

Queries targeting specific specialties:

| # | Query | Expected Behavior | Specialty Filter |
|---|-------|-------------------|------------------|
| 21 | "Do you have AI-powered healthcare platforms?" | ✅ Show cards | specialty="ai-technology", subcategory="ai-platforms" |
| 22 | "What client management tools do you offer?" | ✅ Show cards | specialty="practice-management", subcategory="client-management" |
| 23 | "Show me specialty supplements" | ✅ Show cards | specialty="supplements", subcategory="specialty-supplements" |
| 24 | "Do you have cancer screening tests?" | ✅ Show cards | specialty="testing", subcategory="cancer-screening" |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 6: Description Quality Check**

Verify that entity cards show real, unique descriptions:

| # | Entity | Check Description |
|---|--------|-------------------|
| 25 | Bioinsights | [ ] Real description from vector DB? [ ] Unique (not generic)? |
| 26 | Cerbo | [ ] Real description from vector DB? [ ] Unique (not generic)? |
| 27 | Practice Better | [ ] Real description from vector DB? [ ] Unique (not generic)? |
| 28 | Bioniq | [ ] Real description from vector DB? [ ] Unique (not generic)? |
| 29 | Cancer Check Labs | [ ] Real description from vector DB? [ ] Unique (not generic)? |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 7: Card Display Elements**

Verify card visual elements are correct:

| # | Element | Check |
|---|---------|-------|
| 30 | Image displays | [ ] Images load [ ] Fallback gradient if not available |
| 31 | Business name | [ ] White color (#FFFFFF) [ ] Clickable link [ ] Opens in new tab |
| 32 | Description | [ ] Light gray color [ ] Max 150 chars [ ] No "Features:" label |
| 33 | No rating section | [ ] Ratings removed completely |
| 34 | No category badge | [ ] Category/status badges removed |
| 35 | Horizontal layout | [ ] Image left (20%) [ ] Content right (80%) |
| 36 | Spacing | [ ] Tight spacing (gap="small") [ ] Cards don't overlap |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 8: Card Persistence**

Verify cards persist in chat history:

| # | Test | Check |
|---|------|-------|
| 37 | Ask "What is Bioinsights?" | [ ] Cards appear |
| 38 | Ask follow-up "What is Cerbo?" | [ ] Previous Bioinsights card still visible |
| 39 | Scroll up in chat | [ ] All previous cards preserved |
| 40 | Refresh page | [ ] Chat history loads [ ] Cards reload with messages |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 9: Sidebar Filters (If Implemented)**

| # | Filter | Check |
|---|--------|-------|
| 41 | Category filter | [ ] Shows main categories [ ] Filters results correctly |
| 42 | Specialty filter | [ ] Shows specialties [ ] Filters results correctly |
| 43 | Multiple filters | [ ] Can combine filters [ ] Results update dynamically |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

### **Group 10: Performance**

| # | Metric | Target | Result |
|---|--------|--------|--------|
| 44 | Response time | < 3 seconds | _____ seconds |
| 45 | Card render time | < 1 second | _____ seconds |
| 46 | Image load time | < 2 seconds | _____ seconds |
| 47 | Memory usage | Reasonable | [ ] No memory leaks |

**Result:** [ ] Pass / [ ] Fail  
**Notes:**

---

## 🐛 Bug Tracking

| # | Bug Description | Severity | Status | Notes |
|---|-----------------|----------|--------|-------|
| 1 | | High/Medium/Low | Open/Fixed | |
| 2 | | High/Medium/Low | Open/Fixed | |
| 3 | | High/Medium/Low | Open/Fixed | |

---

## ✅ Test Results Summary

**Date Tested:** __________  
**Tester:** __________

### Overall Results:
- [ ] All tests passed
- [ ] Some tests failed (see notes)
- [ ] Critical issues found (stop testing)

### Pass/Fail by Group:
- Group 1 (General Queries): [ ] Pass [ ] Fail
- Group 2 (Category Queries): [ ] Pass [ ] Fail
- Group 3 (Specific Products): [ ] Pass [ ] Fail
- Group 4 (Explicit Commands): [ ] Pass [ ] Fail
- Group 5 (Specialty-Based): [ ] Pass [ ] Fail
- Group 6 (Description Quality): [ ] Pass [ ] Fail
- Group 7 (Card Display): [ ] Pass [ ] Fail
- Group 8 (Card Persistence): [ ] Pass [ ] Fail
- Group 9 (Sidebar Filters): [ ] Pass [ ] Fail
- Group 10 (Performance): [ ] Pass [ ] Fail

### Key Findings:

**✅ What Works Well:**


**⚠️ Issues Found:**


**🔧 Recommended Fixes:**


---

## 📊 Testing Checklist

Before you start testing:

- [x] Chatbot is running at http://localhost:8501
- [x] Entity database updated with hierarchical structure
- [x] Entity matcher enhanced with specialty search
- [x] Query classifier configured for intelligent card display
- [ ] Browser opened to chatbot URL
- [ ] Test queries prepared
- [ ] Screen ready for screenshots (optional)

---

## 🎯 Quick Test Sequence

**Copy/paste these queries one by one:**

```
1. What is HealthBizHub?
2. What services do you offer?
3. What is Bioinsights?
4. Show me AI platforms
5. Find practice management software
6. Tell me about Cerbo
7. What supplements do you have?
8. Show me supplements
9. What is Bioniq?
10. Do you have cancer screening tests?
```

**Expected Results:**
- Queries 1-2: NO cards
- Queries 3-10: SHOW cards (with proper hierarchy)

---

## 📸 Screenshot Checklist

Capture screenshots of:
- [ ] General query (no cards)
- [ ] Specific product query (with cards)
- [ ] Card display showing hierarchy
- [ ] Multiple cards in chat history
- [ ] Any bugs or issues found

---

**Happy Testing! 🚀**

Check the logs in the terminal for classifier decisions:
- "Cards will be shown: [reason]"
- "Cards skipped: [reason]"
