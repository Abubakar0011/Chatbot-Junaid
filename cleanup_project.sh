#!/bin/bash
# cleanup_project.sh
# Removes unnecessary files from HealthBizHub project

echo ""
echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║         🧹 HealthBizHub Project Cleanup Script                    ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

# Change to project directory
cd /Users/abubakarsaddiq/Desktop/HealthBizHub

# Count files before cleanup
BEFORE_COUNT=$(ls -1 | wc -l | tr -d ' ')

echo "📊 Files before cleanup: $BEFORE_COUNT"
echo ""
echo "🗑️  Removing unnecessary files..."
echo ""

# Remove old documentation
echo "📄 Removing old documentation..."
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
echo "🧪 Removing test files..."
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
echo "📜 Removing old shell scripts..."
rm -f commands_for_tomorrow.sh
rm -f start_chatbot.sh

# Remove duplicate data files
echo "💾 Removing duplicate data files..."
rm -f data/entity_lookup_updated.json
rm -f data/current_taxonomy.json

# Optional: Check these files
if [ -f "data/entity_metadata.json" ]; then
    echo "⚠️  Found data/entity_metadata.json (keeping for now)"
fi

if [ -f "data/healthbizhub_taxonomy.json" ]; then
    echo "⚠️  Found data/healthbizhub_taxonomy.json (keeping for now)"
fi

# Count files after cleanup
AFTER_COUNT=$(ls -1 | wc -l | tr -d ' ')
REMOVED=$((BEFORE_COUNT - AFTER_COUNT))

echo ""
echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                    ✅ Cleanup Complete!                            ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""
echo "📊 Results:"
echo "   • Files before:  $BEFORE_COUNT"
echo "   • Files after:   $AFTER_COUNT"
echo "   • Files removed: $REMOVED"
echo ""
echo "📁 Remaining core files:"
echo ""

# List remaining Python files
echo "🐍 Python Files:"
ls -1 *.py 2>/dev/null | grep -v "__pycache__" | sed 's/^/   • /'
echo ""

# List remaining documentation
echo "📚 Documentation:"
ls -1 *.md 2>/dev/null | sed 's/^/   • /'
echo ""

# List remaining scripts
echo "📜 Scripts:"
ls -1 *.sh 2>/dev/null | sed 's/^/   • /'
echo ""

echo "🎉 Project is now cleaner and more organized!"
echo ""
