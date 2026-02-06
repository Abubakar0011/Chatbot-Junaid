# 🧹 Project Cleanup Plan
**Date:** December 7, 2025  
**Goal:** Remove unnecessary files and organize the project

---

## 📋 Files to Remove

### **1. Old Documentation (Outdated)** ❌

These are from earlier development phases and are no longer needed:

- `CARDS_FINAL_FIX.txt` - Old card fix notes
- `CARDS_REDESIGN_SUMMARY.txt` - Superseded by newer docs
- `CARD_LAYOUT_FIX_NOV30.txt` - Old layout fixes
- `CHATBOT_READY.txt` - Old status file
- `FINAL_HTML_FIX_NOV30.txt` - Fixed HTML issues
- `FINAL_STATUS.md` - Outdated status
- `GOOGLE_MAPS_CARDS_NOV30.md` - Old layout guide
- `HYPERLINKS_FIXED.txt` - Fixed issue notes
- `OPTIMIZATIONS_NOV30.md` - Old optimization notes
- `OPTIMIZATION_SUMMARY.txt` - Old summary
- `PROBLEM_FIXED.txt` - Old problem notes
- `PROJECT_STATUS_NOV28.md` - Old status
- `READY_FOR_TOMORROW.md` - Old planning doc
- `SUCCESS.txt` - Old success notes

### **2. Test/Debug Files** ❌

Used for testing during development, no longer needed:

- `INTEGRATION_COMPLETE.py` - Integration test file
- `api_entities.py` - Old API test
- `entity_cards.html` - Static HTML test
- `extract_entities.py` - One-time extraction script
- `simple_app.py` - Simplified test app
- `simple_chatbot.py` - Simplified test chatbot
- `start_viewer.py` - Old viewer
- `test_card_preview.py` - Card preview test
- `test_crawler_data.py` - Crawler test
- `test_entity_matcher.py` - Entity matcher test
- `test_hybrid_conversation.py` - Conversation test
- `test_image_loading.py` - Image loading test
- `test_optimizations.py` - Optimization test
- `test_vector_store_fix.py` - Vector store test
- `verify_kb.py` - KB verification script

### **3. Old Shell Scripts** ❌

- `commands_for_tomorrow.sh` - Old command list
- `start_chatbot.sh` - Replaced by direct command

### **4. Duplicate Data Files** ❌

- `data/entity_lookup_updated.json` - This was the temporary file, we kept `entity_lookup.json`
- `data/current_taxonomy.json` - Old taxonomy format
- `data/entity_metadata.json` - If duplicate of info in entity_lookup.json
- `data/healthbizhub_taxonomy.json` - If duplicate of taxonomy_structure.json

---

## ✅ Files to Keep

### **Core Application Files** ✅

- `app.py` - Main Streamlit application
- `run.py` - Application runner
- `entity_matcher.py` - Entity matching logic
- `categorize_entities.py` - Entity categorization script
- `build_complete_kb.py` - Knowledge base builder
- `requirements.txt` - Python dependencies
- `setup.sh` - Setup script

### **Configuration** ✅

- `.env` - Environment variables (KEEP SECRET)
- `.env.example` - Example environment file
- `.gitignore` - Git ignore rules
- `config/config.yaml` - App configuration

### **Current Documentation** ✅

- `README.md` - Project readme
- `PROJECT_STRUCTURE.md` - Project structure guide
- `CATEGORIZATION_COMPLETE.md` - Current categorization status
- `CARD_DISPLAY_LOGIC.md` - Card display rules
- `TEST_PLAN_HIERARCHICAL.md` - Current test plan
- `API_SPECIFICATION.md` - API specification
- `STRUCTURE_ANALYSIS.md` - Database structure analysis
- `SOLUTION_SUMMARY.md` - Solution documentation
- `INTELLIGENT_QUERY_PROCESSING.md` - Query processing guide
- `TEST_CASES_INTELLIGENT_CARDS.md` - Test cases
- `COMPLETE_DATA_FLOW.md` - Data flow documentation
- `ENTITY_CARDS_GUIDE.md` - Entity cards guide
- `ENTITY_MATCHING_IMPROVEMENTS.md` - Entity matching guide
- `FRONTEND_INTEGRATION_GUIDE.md` - Frontend integration
- `HYBRID_MEMORY_GUIDE.md` - Memory system guide
- `KB_BUILD_STATUS.md` - Knowledge base status

### **Data Files** ✅

- `data/entity_lookup.json` - Main entity database
- `data/entity_lookup_backup.json` - Backup (for safety)
- `data/taxonomy_structure.json` - Hierarchical taxonomy
- `data/vector_db/` - Vector database
- `data/crawled_documents_cache.pkl` - Crawled data cache

### **Source Code** ✅

- `src/` - All source code modules
- `utilities/` - Utility scripts
- `venv/` - Virtual environment

### **Python Cache** ⚠️

- `__pycache__/` - Can be regenerated, but keep for now

---

## 🗑️ Cleanup Script

```bash
#!/bin/bash
# cleanup_project.sh

echo "🧹 Starting project cleanup..."

# Remove old documentation
rm -f CARDS_FINAL_FIX.txt
rm -f CARDS_REDESIGN_SUMMARY.txt
rm -f CARD_LAYOUT_FIX_NOV30.txt
rm -f CHATBOT_READY.txt
rm -f FINAL_HTML_FIX_NOV30.txt
rm -f FINAL_STATUS.md
rm -f GOOGLE_MAPS_CARDS_NOV30.md
rm -f HYPERLINKS_FIXED.txt
rm -f OPTIMIZATIONS_NOV30.md
rm -f OPTIMIZATION_SUMMARY.txt
rm -f PROBLEM_FIXED.txt
rm -f PROJECT_STATUS_NOV28.md
rm -f READY_FOR_TOMORROW.md
rm -f SUCCESS.txt

# Remove test files
rm -f INTEGRATION_COMPLETE.py
rm -f api_entities.py
rm -f entity_cards.html
rm -f extract_entities.py
rm -f simple_app.py
rm -f simple_chatbot.py
rm -f start_viewer.py
rm -f test_card_preview.py
rm -f test_crawler_data.py
rm -f test_entity_matcher.py
rm -f test_hybrid_conversation.py
rm -f test_image_loading.py
rm -f test_optimizations.py
rm -f test_vector_store_fix.py
rm -f verify_kb.py

# Remove old shell scripts
rm -f commands_for_tomorrow.sh
rm -f start_chatbot.sh

# Remove duplicate data files
rm -f data/entity_lookup_updated.json
rm -f data/current_taxonomy.json

# Optional: Check if these are duplicates before removing
# rm -f data/entity_metadata.json
# rm -f data/healthbizhub_taxonomy.json

echo "✅ Cleanup complete!"
echo ""
echo "📊 Remaining files:"
ls -1 *.py *.md *.sh 2>/dev/null | wc -l
echo "   Python files and docs"
```

---

## 📁 Recommended Folder Structure After Cleanup

```
HealthBizHub/
├── .env                          # Environment variables (SECRET)
├── .env.example                  # Example environment file
├── .gitignore                    # Git ignore rules
├── README.md                     # Project readme
├── requirements.txt              # Python dependencies
├── setup.sh                      # Setup script
├── cleanup_project.sh            # This cleanup script (NEW)
│
├── app.py                        # Main Streamlit app
├── run.py                        # App runner
├── build_complete_kb.py          # KB builder
├── entity_matcher.py             # Entity matcher
├── categorize_entities.py        # Entity categorizer
│
├── config/
│   └── config.yaml               # App configuration
│
├── data/
│   ├── entity_lookup.json        # Main entity database
│   ├── entity_lookup_backup.json # Backup
│   ├── taxonomy_structure.json   # Hierarchical taxonomy
│   ├── crawled_documents_cache.pkl
│   └── vector_db/                # Vector database
│
├── docs/                         # All documentation (ORGANIZED)
│   ├── README.md                 # Docs index
│   ├── setup/
│   │   ├── INSTALLATION.md
│   │   └── CONFIGURATION.md
│   ├── architecture/
│   │   ├── PROJECT_STRUCTURE.md
│   │   ├── COMPLETE_DATA_FLOW.md
│   │   └── STRUCTURE_ANALYSIS.md
│   ├── features/
│   │   ├── ENTITY_CARDS_GUIDE.md
│   │   ├── CARD_DISPLAY_LOGIC.md
│   │   ├── INTELLIGENT_QUERY_PROCESSING.md
│   │   └── ENTITY_MATCHING_IMPROVEMENTS.md
│   ├── guides/
│   │   ├── FRONTEND_INTEGRATION_GUIDE.md
│   │   ├── HYBRID_MEMORY_GUIDE.md
│   │   └── API_SPECIFICATION.md
│   ├── testing/
│   │   ├── TEST_PLAN_HIERARCHICAL.md
│   │   └── TEST_CASES_INTELLIGENT_CARDS.md
│   └── status/
│       ├── CATEGORIZATION_COMPLETE.md
│       ├── KB_BUILD_STATUS.md
│       └── SOLUTION_SUMMARY.md
│
├── src/
│   ├── __init__.py
│   ├── chatbot.py
│   ├── main.py
│   ├── agents/
│   ├── chains/
│   ├── embeddings/
│   ├── retrievers/
│   └── utils/
│
├── utilities/
│   ├── call_llm.py
│   └── web_crawler.py
│
└── venv/                         # Virtual environment
```

---

## ⚠️ Before Running Cleanup

**Backup important files:**

```bash
# Create backup directory
mkdir -p ../HealthBizHub_backup_$(date +%Y%m%d)

# Backup key files
cp -r data/ ../HealthBizHub_backup_$(date +%Y%m%d)/
cp .env ../HealthBizHub_backup_$(date +%Y%m%d)/
cp *.md ../HealthBizHub_backup_$(date +%Y%m%d)/
```

---

## 🎯 Action Plan

1. **Review this cleanup plan** - Confirm files to remove
2. **Create backup** - Just in case
3. **Run cleanup script** - Remove unnecessary files
4. **Organize documentation** - Move to `docs/` folder (optional)
5. **Test chatbot** - Ensure everything still works
6. **Update .gitignore** - Ignore test files in future

---

## 📊 Expected Results

**Before Cleanup:**
- ~60 files in root directory
- Mix of old and new documentation
- Test files scattered around

**After Cleanup:**
- ~15 core files in root directory
- Clear organization
- Only current documentation
- Easier to navigate

---

**Ready to proceed with cleanup?** ✅
