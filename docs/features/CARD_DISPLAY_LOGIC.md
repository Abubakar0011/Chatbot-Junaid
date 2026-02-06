# Entity Card Display Logic - Updated Dec 5, 2025

## ✅ **SHOW CARDS** - When User Asks:

### 1. **Explicit Show/Find Commands**
```
✅ "Show me practice management software"
✅ "Find me AI-powered healthcare platforms"
✅ "Recommend some supplements"
✅ "Looking for marketing services"
✅ "Compare EHR systems"
✅ "What are the best supplements?"
✅ "Top 5 practice management tools"
```
**Reason:** User explicitly wants to SEE products/services

---

### 2. **Specific Product/Service Queries**
```
✅ "What is Bioinsights?"
✅ "Tell me about Cerbo"
✅ "How does Practice Better work?"
✅ "What does AdOutreach offer?"
✅ "Tell me about AI-powered healthcare platforms"
```
**Reason:** User asking about SPECIFIC entity → show card with details

---

### 3. **Deep Dive Questions (Following Hierarchy)**
```
User Flow Example:
❌ "What is HealthBizHub?" → Answer only (no cards)
❌ "What services do you offer?" → Answer only (no cards)
✅ "Tell me about your AI services" → Show cards (specific category)
✅ "What AI-powered healthcare platforms do you have?" → Show cards
✅ "Show me Bioinsights" → Show card (specific product)
```
**Reason:** User has drilled down to specific level

---

## ❌ **DON'T SHOW CARDS** - When User Asks:

### 1. **High-Level General Queries**
```
❌ "What is HealthBizHub?"
❌ "Tell me about HealthBizHub"
❌ "What does HealthBizHub do?"
```
**Reason:** General overview, not looking for specific products

---

### 2. **Category/Service Listing Questions**
```
❌ "What services do you offer?"
❌ "What categories do you work in?"
❌ "What types of products do you have?"
❌ "What business services are available?"
```
**Reason:** User wants overview/list, not ready to see specific cards yet

---

### 3. **General Educational Questions**
```
❌ "How does functional medicine work?"
❌ "What is practice management?"
❌ "Explain EHR systems"
❌ "What are supplements?"
```
**Reason:** Educational query, not product-specific

---

## 🎯 **The Logic Flow:**

### **Step 1: Check if General About HealthBizHub**
```
Query: "What is HealthBizHub"
└─> HIGH-LEVEL GENERAL → NO CARDS ❌
```

### **Step 2: Check if Listing Query**
```
Query: "What services do you offer"
└─> CATEGORY LISTING → NO CARDS ❌
```

### **Step 3: Check if Specific Product/Service**
```
Query: "What is Bioinsights"
├─> Mentions specific product name
└─> SHOW CARD ✅
```

### **Step 4: Check if Explicit Show Command**
```
Query: "Show me AI platforms"
├─> Contains "show me"
└─> SHOW CARDS ✅
```

---

## 📊 **Test Scenarios:**

### **Scenario 1: New User Exploring**
```
User: "What is HealthBizHub?"
Bot: [Detailed answer about HealthBizHub]
Cards: ❌ NO

User: "What services do you offer?"
Bot: [List of main categories: AI, Practice Management, Marketing, etc.]
Cards: ❌ NO

User: "Tell me about your AI services"
Bot: [Info about AI category + available platforms]
Cards: ✅ YES (Shows: Bioinsights, other AI platforms)

User: "What is Bioinsights?"
Bot: [Detailed info about Bioinsights]
Cards: ✅ YES (Shows: Bioinsights card with details)
```

---

### **Scenario 2: User Knows What They Want**
```
User: "Show me practice management software"
Bot: [Brief intro about practice management]
Cards: ✅ YES (Shows: Cerbo, Practice Better, etc.)

User: "Tell me more about Cerbo"
Bot: [Detailed info about Cerbo]
Cards: ✅ YES (Shows: Cerbo card)
```

---

### **Scenario 3: Direct Product Query**
```
User: "What is Practice Better?"
Bot: [Info about Practice Better]
Cards: ✅ YES (Shows: Practice Better card)

User: "How much does it cost?"
Bot: [Pricing info]
Cards: ✅ YES (Still shows Practice Better card - context maintained)
```

---

## 🔧 **Updated Classifier Keywords:**

### **Show Product Keywords (High Priority):**
- "show me", "find me", "recommend", "suggest"
- "looking for", "search for", "browse"
- "compare", "which one", "which product"
- "best", "top rated", "top 5"

### **Entity Indicators (Triggers Cards):**
- **Services:** bioinsights, cerbo, practice better, hipaamate, adoutreach
- **Products:** fullscript, wellevate, bioniq, xymogen, purity coffee
- **Testing:** genova diagnostics, vibrant wellness, cancer check labs
- **Types:** "ehr system", "ai platform", "marketing agency"

### **General Info Keywords (No Cards):**
- "what is healthbizhub", "about healthbizhub"
- "what services", "what categories", "what types"
- "list of", "overview of"

---

## ✅ **Success Criteria:**

### **MUST Show Cards:**
1. ✅ "Show me supplements" → Shows supplement cards
2. ✅ "What is Cerbo?" → Shows Cerbo card
3. ✅ "Find AI platforms" → Shows AI platform cards
4. ✅ "Tell me about Bioinsights" → Shows Bioinsights card

### **MUST NOT Show Cards:**
1. ❌ "What is HealthBizHub?" → Just text answer
2. ❌ "What services do you offer?" → Just text list
3. ❌ "What categories do you have?" → Just text answer
4. ❌ "How does EHR work?" → Just educational answer

---

## 🚀 **Expected User Experience:**

```
=== GOOD FLOW ===

User: "What is HealthBizHub?"
Bot: HealthBizHub is a comprehensive platform connecting healthcare 
     professionals with essential business services, products, and 
     resources...
     
     [No cards - clean text answer]

User: "What business services do you have?"
Bot: We offer services in several categories:
     • AI & Technology (platforms, diagnostics)
     • Practice Management (EHR, client management)
     • Marketing & Advertising
     • Financial Services
     • Legal & Compliance
     
     [No cards - just category overview]

User: "Show me AI services"
Bot: Here are our AI-powered healthcare services:
     
     🎯 Related Services & Products (2 found)
     
     [Card: Bioinsights - AI-powered diagnostic platform]
     [Card: Other AI platform if available]

User: "Tell me about Bioinsights"
Bot: Bioinsights is an AI-powered healthcare platform...
     
     [Card: Bioinsights with full details, description, link]
```

---

**Status:** ✅ Classifier updated and ready to test!
