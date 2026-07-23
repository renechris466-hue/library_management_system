# streamlit/register_ocr_page.py
"""
Streamlit page for processing library borrow register with OCR
"""

import streamlit as st
from pathlib import Path
import sys
import tempfile
from PIL import Image
import cv2
import numpy as np
from streamlit.theme import apply_fintech_theme

apply_fintech_theme()

sys.path.insert(0, str(Path(__file__).parent.parent))

from ocr.register_processor import RegisterProcessor
from ocr.database_updater import DatabaseUpdater

def display_register_ocr():
    """Display OCR register processing interface"""
    
    st.markdown("""
    <h2 style='color:#818CF8;'>📖 Library Register OCR Processing</h2>
    <p>Upload a photograph of the library borrow register to extract and process the data</p>
    <hr>
    """, unsafe_allow_html=True)
    
    # Create two columns
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📤 Upload Register Image")
        uploaded_file = st.file_uploader(
            "Choose an image of the borrow register",
            type=['jpg', 'jpeg', 'png', 'bmp'],
            help="Supported formats: JPG, PNG, BMP"
        )
        
        if uploaded_file:
            # Display preview
            st.image(uploaded_file, caption="Uploaded Register Image", use_column_width=True)
            
            # Show image properties
            image = Image.open(uploaded_file)
            st.text(f"Image Size: {image.size[0]}x{image.size[1]} px")
    
    with col2:
        st.subheader("⚙️ Processing Options")
        
        matching_threshold = st.slider(
            "Employee Matching Confidence Threshold",
            min_value=0.5,
            max_value=1.0,
            value=0.6,
            step=0.05,
            help="Higher threshold = stricter matching (0.5 to 1.0)"
        )
        
        # Processing configuration
        st.info("""
        **Processing Steps:**
        1. 🖼️ Image preprocessing (contrast enhancement, noise removal)
        2. 📖 OCR text extraction using Tesseract
        3. 🔄 Data parsing and validation
        4. 👤 Employee name matching
        5. 💾 Database update with transactions
        """)
    
    # Process button
    if uploaded_file:
        if st.button("🚀 Process Register & Update Database", key="process_register"):
            with st.spinner("⏳ Processing register image... This may take a minute"):
                try:
                    # Save uploaded file temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp:
                        tmp.write(uploaded_file.getbuffer())
                        temp_path = tmp.name
                    
                    # Initialize processor
                    processor = RegisterProcessor()
                    
                    # Extract records
                    st.info("📖 Extracting records from image...")
                    records = processor.extract_register_records(temp_path)
                    
                    if not records:
                        st.error("❌ No records found in the image. Please ensure the image is clear and contains the register table.")
                        return
                    
                    st.success(f"✅ Found {len(records)} records in the register")
                    
                    # Display extracted data
                    st.subheader("📊 Extracted Register Data")
                    
                    df_display = []
                    for record in records:
                        df_display.append({
                            'Book Name': record['book_name'],
                            'Borrower Name': record['borrower_name'],
                            'Borrow Date': str(record['borrow_date']),
                            'Return Date': str(record['return_date']) if record['return_date'] else '-'
                        })
                    
                    import pandas as pd
                    df = pd.DataFrame(df_display)
                    st.dataframe(df, use_container_width=True)
                    
                    # Update database
                    st.info("🔄 Matching with employee database and updating...")
                    updater = DatabaseUpdater()
                    results = updater.process_records(records, matching_threshold=matching_threshold)
                    updater.close()
                    
                    # Display results
                    st.subheader("📈 Processing Results")
                    
                    # Metrics
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Total Records", results['total_records'])
                    with col2:
                        st.metric("✅ Successful", results['successful'], delta=None)
                    with col3:
                        st.metric("❌ Failed", results['failed'], delta=None)
                    with col4:
                        st.metric("👤 Matched", results['matched_employees'], delta=None)
                    
                    # Detailed transactions
                    if results['transactions']:
                        st.subheader("📝 Transaction Details")
                        
                        txn_display = []
                        for txn in results['transactions']:
                            txn_display.append({
                                'Book': txn['book'],
                                'Borrower': txn['borrower'],
                                'Employee Match': '✅ Yes' if txn['employee_matched'] else '❌ No',
                                'Confidence': f"{txn['match_ratio']:.1%}",
                                'Borrow Date': txn['borrow_date'],
                                'Return Date': txn['return_date'] if txn['return_date'] else '-'
                            })
                        
                        df_txn = pd.DataFrame(txn_display)
                        st.dataframe(df_txn, use_container_width=True)
                    
                    # Success message
                    st.success(f"✅ Successfully processed and added {results['successful']} transactions to the database!")
                    
                    # Export option
                    st.subheader("💾 Export Results")
                    if st.button("Download Transaction Report (CSV)"):
                        csv = pd.DataFrame(txn_display).to_csv(index=False)
                        st.download_button(
                            label="📥 Download CSV",
                            data=csv,
                            file_name="register_transactions.csv",
                            mime="text/csv"
                        )
                
                except Exception as e:
                    st.error(f"❌ Error processing image: {str(e)}")
                    import traceback
                    st.text(traceback.format_exc())

if __name__ == "__main__":
    display_register_ocr()
