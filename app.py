"""Simple Streamlit UI for HealthBizHub RAG Chatbot."""

import streamlit as st
import time
import hashlib
from datetime import datetime
from src.chatbot import HealthBizHubChatbot
# Entity extractor and card generator removed - will be rebuilt with real data
# from src.utils.entity_extractor import EntityExtractor
# from src.utils.card_generator import CardGenerator


def render_entity_cards(entities, chatbot=None):
    """Render entity cards in Google Maps style with real descriptions."""
    if not entities:
        return
    
    # Simple CSS for link styling
    st.markdown("""
    <style>
    a {
        text-decoration: none !important;
    }
    a:hover {
        text-decoration: underline !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Display each entity
    for entity in entities:
        # Get entity data
        name = entity.get('name', 'Unknown')
        url = entity.get('url', '#')
        
        # Get real description from vector database
        real_desc = None
        if chatbot and hasattr(chatbot, 'vector_retriever'):
            try:
                # Search for this specific entity
                docs = chatbot.vector_retriever.retriever.get_relevant_documents(
                    f"{name} description", k=1
                )
                if docs and len(docs) > 0:
                    # Extract first sentence or first 150 chars
                    content = docs[0].page_content
                    sentences = content.split('.')
                    if sentences:
                        real_desc = sentences[0].strip() + '.'
                        # Limit to 150 characters
                        if len(real_desc) > 150:
                            real_desc = real_desc[:147] + '...'
            except Exception:
                pass
        
        # Use the real description we fetched
        final_desc = real_desc if real_desc else entity.get('description', f'Connect with {name}')
        image_path = entity.get('image', '')
        
        # Build full image URL
        if image_path and not image_path.startswith('http'):
            base_url = 'https://www.healthbizhub.com'
            image_url = f'{base_url}{image_path}'
        else:
            image_url = image_path
        
        # Create columns for layout
        col1, col2 = st.columns([1, 4], gap="small")
        
        with col1:
            # Display image
            if image_url:
                try:
                    st.image(image_url, width=140)
                except Exception:
                    # Fallback gradient box
                    st.markdown(f'''
                    <div style="width:140px; height:140px;
                    background:linear-gradient(135deg, #667eea, #764ba2);
                    display:flex; align-items:center;
                    justify-content:center; border-radius:8px;">
                        <span style="font-size:48px; color:white;
                        font-weight:bold;">{name[0]}</span>
                    </div>
                    ''', unsafe_allow_html=True)
            else:
                # No image fallback
                st.markdown(f'''
                <div style="width:140px; height:140px;
                background:linear-gradient(135deg, #667eea, #764ba2);
                display:flex; align-items:center;
                justify-content:center; border-radius:8px;">
                    <span style="font-size:48px; color:white;
                    font-weight:bold;">{name[0]}</span>
                </div>
                ''', unsafe_allow_html=True)
        
        with col2:
            # Display business name (clickable)
            st.markdown(
                f'<a href="{url}" target="_blank" '
                f'style="font-size:18px; font-weight:600; '
                f'color:#FFFFFF; text-decoration:none;">'
                f'{name}</a>',
                unsafe_allow_html=True
            )
            
            # Display description (real description from database)
            st.markdown(
                f'<div style="font-size:13px; '
                f'color:#E8EAED; line-height:1.6; '
                f'margin-top:5px;">'
                f'{final_desc}'
                f'</div>',
                unsafe_allow_html=True
            )
        
        # Add spacing between cards
        st.markdown("<br>", unsafe_allow_html=True)

# Page config
st.set_page_config(
    page_title="HealthBizHub Chatbot",
    page_icon="🤖",
    layout="wide",  # Changed to wide for better sidebar support
    initial_sidebar_state="expanded"
)

# Initialize chatbot
@st.cache_resource
def load_chatbot():
    """Load and setup the chatbot (cached for performance)."""
    chatbot = HealthBizHubChatbot()
    chatbot.setup(rebuild_index=False)
    return chatbot


# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Performance metrics
    if "metrics" not in st.session_state:
        st.session_state.metrics = {
            "total_queries": 0,
            "total_entities_shown": 0,
            "avg_response_time": 0.0,
            "response_times": []
        }
    
    st.subheader("📊 Performance Metrics")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Queries", st.session_state.metrics["total_queries"])
        st.metric(
            "Entities Shown",
            st.session_state.metrics["total_entities_shown"]
        )
    with col2:
        avg_time = st.session_state.metrics["avg_response_time"]
        st.metric("Avg Response", f"{avg_time:.2f}s")
        st.metric("Chat History", len(st.session_state.get("messages", [])))
    
    st.divider()
    
    # Entity category filter
    st.subheader("🔍 Filter Entity Cards")
    show_services = st.checkbox("Services", value=True)
    show_supplements = st.checkbox("Supplements", value=True)
    show_testing = st.checkbox("Testing", value=True)
    show_education = st.checkbox("Education", value=True)
    show_other = st.checkbox("Other", value=True)
    
    # Store filter settings in session state
    st.session_state.category_filters = {
        "services": show_services,
        "supplements": show_supplements,
        "testing": show_testing,
        "education": show_education,
        "other": show_other
    }
    
    st.divider()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.metrics = {
            "total_queries": 0,
            "total_entities_shown": 0,
            "avg_response_time": 0.0,
            "response_times": []
        }
        st.rerun()
    
    # Info section
    st.divider()
    st.caption("💡 **Tips:**")
    st.caption("• Ask about specific companies")
    st.caption("• Filter entity cards by category")
    st.caption("• Click entity names to visit websites")


# Main content area
# Title
st.title("🤖 HealthBizHub Chatbot")
st.markdown("Ask me anything about HealthBizHub services and products!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        # Render entity cards if present
        if message["role"] == "assistant" and "entities" in message:
            if message["entities"]:
                st.markdown("---")
                st.markdown(
                    f"### 🎯 Related Services & Products "
                    f"({len(message['entities'])} found)"
                )
                chatbot = load_chatbot()
                render_entity_cards(message["entities"], chatbot)

# Chat input
if prompt := st.chat_input("Type your question here..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get bot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                chatbot = load_chatbot()
                
                # Track response time
                start_time = time.time()
                
                # Get response
                response = chatbot.chat(prompt)
                
                # Calculate response time
                response_time = time.time() - start_time
                
                # Update metrics
                st.session_state.metrics["total_queries"] += 1
                st.session_state.metrics["response_times"].append(response_time)
                st.session_state.metrics["avg_response_time"] = sum(
                    st.session_state.metrics["response_times"]
                ) / len(st.session_state.metrics["response_times"])
                
                # Display main response
                st.markdown(response)
                
                # Intelligent card display: Only show if classifier says so
                show_cards = getattr(chatbot, 'should_show_cards', False)
                
                # Initialize top_entities
                top_entities = []
                
                # Check if entities were extracted AND cards should be shown
                if show_cards and hasattr(chatbot, 'last_entities') and chatbot.last_entities:
                    # Filter entities based on sidebar selections
                    category_filters = st.session_state.get(
                        "category_filters",
                        {
                            "services": True,
                            "supplements": True,
                            "testing": True,
                            "education": True,
                            "other": True
                        }
                    )
                    
                    filtered_entities = [
                        entity for entity in chatbot.last_entities
                        if category_filters.get(
                            entity.get('category', 'other').lower(),
                            True
                        )
                    ]
                    
                    # Update entity count metric
                    st.session_state.metrics["total_entities_shown"] += len(
                        filtered_entities
                    )
                    
                    if filtered_entities:
                        st.markdown("---")
                        st.markdown(
                            f"### 🎯 Related Services & Products "
                            f"({len(filtered_entities)} found)"
                        )
                        
                        # Limit to top 3-5 most relevant results
                        top_entities = filtered_entities[:5]
                        
                        # Render entity cards using function with chatbot
                        render_entity_cards(top_entities, chatbot)
                
                # Add assistant message to chat history with entities
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "entities": top_entities
                })
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg
                })
