# 🧪 Quick Testing Guide - HealthBizHub Chatbot
**Date:** December 7, 2025  
**Chatbot URL:** http://localhost:8501

---

## 🎯 What to Test

You're testing the **hierarchical entity categorization** and **intelligent card display** features.

---

## ✅ Quick Test Queries

Copy these queries into the chatbot one by one:

### **Group 1: NO CARDS Expected** ❌

```
1. What is HealthBizHub?
```
**Expected:** Answer WITHOUT cards

```
2. What services do you offer?
```
**Expected:** Answer WITHOUT cards

```
3. Tell me about your business
```
**Expected:** Answer WITHOUT cards

---

### **Group 2: SHOW CARDS Expected** ✅

```
4. What is Cerbo?
```
**Expected:** Show 1-2 cards with Cerbo info  
**Check:** Business name in white, description is real and unique

```
5. Tell me about BioInsights
```
**Expected:** Show card for BioInsights  
**Check:** Hierarchy shows: Business Services → AI & Technology → AI Platforms

```
6. Show me AI platforms
```
**Expected:** Show multiple AI-related cards  
**Check:** All cards are AI/technology specialty

```
7. Find practice management software
```
**Expected:** Show practice management tools  
**Check:** Cards show EHR systems, client management tools

```
8. Recommend supplements
```
**Expected:** Show supplement cards  
**Check:** All cards are supplement-related products

---

## 📋 What to Check

For each query, verify:

### **1. Card Display Logic:**
- [ ] Cards appear ONLY when they should (see groups above)
- [ ] NO cards on general queries about HealthBizHub
- [ ] Cards show for specific product queries

### **2. Card Visual Elements:**
- [ ] Image displays (or gradient fallback if image missing)
- [ ] Business name in **white color** (#FFFFFF)
- [ ] Business name is **clickable** (opens in new tab)
- [ ] Description is **real and unique** (not generic)
- [ ] Description max 150 characters
- [ ] NO rating section (removed)
- [ ] NO category badge (removed)
- [ ] Horizontal layout: image left (20%), content right (80%)

### **3. Card Content Quality:**
- [ ] Each entity has **different description**
- [ ] Descriptions are **relevant** to the product
- [ ] Descriptions pulled from vector database (real content)
- [ ] NOT generic template text

### **4. Card Persistence:**
- [ ] Ask "What is Cerbo?" → cards appear
- [ ] Ask "What is BioInsights?" → NEW cards appear
- [ ] Scroll up → previous Cerbo card still visible
- [ ] Cards persist in chat history

### **5. Terminal Logs:**
Look for these in the terminal where chatbot is running:

```
✅ Loaded 197 entities for matching
Cards skipped: High-level informational query
Cards will be shown: Query about specific product/service (X entities found)
```

---

## 🐛 Issues to Watch For

| Issue | What to Check |
|-------|--------------|
| **Too many cards** | Are 100+ entities showing when only 3-5 expected? |
| **Same descriptions** | Are all cards showing identical text? |
| **Cards on general queries** | Cards appearing for "What is HealthBizHub?"? |
| **No cards on specific queries** | "What is Cerbo?" not showing card? |
| **Images not loading** | Check if gradient fallback appears |
| **Wrong colors** | Business name should be white, not blue |

---

## 📊 Test Results Template

Use this to record your findings:

```
TEST SESSION: December 7, 2025

✅ WORKING CORRECTLY:
- 
- 
- 

⚠️ ISSUES FOUND:
- 
- 
- 

💡 SUGGESTIONS:
- 
- 
- 

📸 SCREENSHOTS:
(Attach screenshots of any issues)
```

---

## 🚀 After Testing

Once you're done testing, let me know:

1. **What worked well** ✅
2. **What needs improvement** ⚠️
3. **Any bugs or issues** 🐛
4. **Your suggestions** 💡

I'll then:
- Review your feedback
- Suggest specific improvements
- Implement fixes if needed
- Optimize performance

---

## 📱 Quick Reference

**Chatbot URL:** http://localhost:8501  
**Test Plan:** `docs/testing/TEST_PLAN_HIERARCHICAL.md`  
**Terminal Logs:** Check terminal where `streamlit run app.py` is running  
**Stop Chatbot:** Press `Ctrl+C` in terminal

---

## 💡 Testing Tips

1. **Test one query at a time** - Don't rush
2. **Check terminal logs** - They show why cards appear/don't appear
3. **Scroll through chat history** - Verify cards persist
4. **Try edge cases** - Misspellings, partial names, etc.
5. **Take screenshots** - Especially of any issues

---

**Happy Testing! 🎉**

When you're ready, share your findings and I'll provide detailed improvement suggestions!
