"""
DB Inquiry - Retail Database Q&A Application

A Streamlit application that allows users to ask natural language questions
about retail inventory data and get answers through AI-powered SQL query generation.
"""

import streamlit as st
import logging
from typing import Optional

from langchain_helper import get_few_shots_db_chain
from config import Config

# Configure page
st.set_page_config(
    page_title="DB Inquiry - Retail Q&A",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Setup logging
logger = logging.getLogger(__name__)

def initialize_session_state():
    """Initialize session state variables."""
    if 'chain' not in st.session_state:
        st.session_state.chain = None
    if 'query_history' not in st.session_state:
        st.session_state.query_history = []

def get_chain():
    """Get or create the database query chain."""
    if st.session_state.chain is None:
        try:
            with st.spinner("Initializing AI model and database connection..."):
                st.session_state.chain = get_few_shots_db_chain()
            st.success("✅ System initialized successfully!")
        except Exception as e:
            st.error(f"❌ Failed to initialize system: {str(e)}")
            logger.error(f"Chain initialization failed: {e}")
            return None
    return st.session_state.chain

def main():
    """Main application function."""
    initialize_session_state()
    
    # Header
    st.title("🛍️ DB Inquiry - Retail Database Q&A")
    st.markdown("""
    Ask questions about your retail inventory in natural language and get instant answers!
    
    **Example questions you can ask:**
    - How many Nike t-shirts do we have in stock?
    - What's the total value of all medium size t-shirts?
    - How much revenue would we generate from selling all Levi's shirts?
    """)
    
    # Sidebar
    with st.sidebar:
        st.header("📊 System Info")
        st.info(f"Model: {Config.MODEL_NAME}")
        st.info(f"Database: {Config.DB_NAME}")
        
        if st.button("🔄 Reset Connection"):
            st.session_state.chain = None
            st.experimental_rerun()
        
        # Query history
        if st.session_state.query_history:
            st.header("📝 Recent Queries")
            for i, (question, _) in enumerate(reversed(st.session_state.query_history[-5:])):
                if st.button(f"🔄 {question[:50]}...", key=f"history_{i}"):
                    st.session_state.selected_question = question
    
    # Main interface
    col1, col2 = st.columns([3, 1])
    
    with col1:
        question = st.text_input(
            "💬 Ask your question:",
            placeholder="e.g., How many white Nike t-shirts do we have in XS size?",
            value=getattr(st.session_state, 'selected_question', '')
        )
    
    with col2:
        ask_button = st.button("🚀 Ask", type="primary", use_container_width=True)
    
    # Process question
    if (ask_button or question) and question.strip():
        chain = get_chain()
        
        if chain is not None:
            try:
                with st.spinner("🤔 Thinking and querying database..."):
                    answer = chain.run(question)
                
                # Display results
                st.markdown("### 💡 Answer:")
                st.success(answer)
                
                # Add to history
                st.session_state.query_history.append((question, answer))
                
                # Show additional info in expander
                with st.expander("🔍 View Query Details"):
                    st.markdown("**Your Question:**")
                    st.write(question)
                    st.markdown("**AI Generated Answer:**")
                    st.write(answer)
                
            except Exception as e:
                st.error(f"❌ An error occurred while processing your question: {str(e)}")
                logger.error(f"Query processing failed: {e}")
                
                with st.expander("🐛 Error Details"):
                    st.code(str(e))
    
    elif ask_button and not question.strip():
        st.warning("⚠️ Please enter a question first!")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; font-size: 0.8em;'>
            Built with ❤️ using Streamlit, LangChain, and Google's Generative AI
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        st.error(f"Application error: {str(e)}")
        logger.error(f"Application error: {e}")