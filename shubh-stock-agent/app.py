import streamlit as st
import re
import pandas as pd
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="Shubh's Stock Agent",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark mode and styling
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stTextArea textarea {
        background-color: #262730;
        color: #fafafa;
        border: 1px solid #4a4a4a;
    }
    .stButton button {
        background-color: #ff4b4b;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 10px 20px;
        font-weight: bold;
    }
    .stButton button:hover {
        background-color: #ff3333;
    }
    .metric-card {
        background-color: #262730;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #4a4a4a;
        margin: 10px 0;
    }
    .recommendation-card {
        background-color: #1e1e1e;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #ff4b4b;
        margin: 15px 0;
    }
    .buy { border-left-color: #00ff88 !important; }
    .sell { border-left-color: #ff4444 !important; }
    .hold { border-left-color: #ffaa00 !important; }
    .header {
        text-align: center;
        padding: 20px;
        background: linear-gradient(90deg, #ff4b4b, #ff6b6b);
        border-radius: 10px;
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = True

def toggle_theme():
    st.session_state.dark_mode = not st.session_state.dark_mode

def extract_stock_info(text):
    """Extract stock information from pasted text"""
    stock_info = {}
    
    # Extract stock name
    stock_name_pattern = r'(?:Stock|Company|Scrip|Symbol)[:\s]+([A-Za-z0-9\s&]+?)(?:\n|$|CMP|Price|₹)'
    stock_name_match = re.search(stock_name_pattern, text, re.IGNORECASE)
    if stock_name_match:
        stock_info['name'] = stock_name_match.group(1).strip()
    
    # Extract CMP (Current Market Price)
    cmp_pattern = r'(?:CMP|Current Price|Market Price|Price)[:\s]*₹?\s*([0-9,]+\.?[0-9]*)'
    cmp_match = re.search(cmp_pattern, text, re.IGNORECASE)
    if cmp_match:
        stock_info['cmp'] = float(cmp_match.group(1).replace(',', ''))
    
    # Extract PE Ratio
    pe_pattern = r'(?:PE|P/E|P/E Ratio)[:\s]*([0-9]+\.?[0-9]*)'
    pe_match = re.search(pe_pattern, text, re.IGNORECASE)
    if pe_match:
        stock_info['pe'] = float(pe_match.group(1))
    
    # Extract ROCE
    roce_pattern = r'(?:ROCE|Return on Capital Employed)[:\s]*([0-9]+\.?[0-9]*)%?'
    roce_match = re.search(roce_pattern, text, re.IGNORECASE)
    if roce_match:
        stock_info['roce'] = float(roce_match.group(1))
    
    # Extract RSI
    rsi_pattern = r'(?:RSI|Relative Strength Index)[:\s]*([0-9]+\.?[0-9]*)'
    rsi_match = re.search(rsi_pattern, text, re.IGNORECASE)
    if rsi_match:
        stock_info['rsi'] = float(rsi_match.group(1))
    
    # Extract Sales/Revenue
    sales_pattern = r'(?:Sales|Revenue|Turnover)[:\s]*₹?\s*([0-9,]+\.?[0-9]*)\s*(?:Cr|Lakh|Crore|Lac)'
    sales_match = re.search(sales_pattern, text, re.IGNORECASE)
    if sales_match:
        stock_info['sales'] = sales_match.group(1)
    
    # Check if it's IPO data
    ipo_patterns = ['IPO', 'Initial Public Offering', 'Issue Price', 'GMP', 'Grey Market Premium']
    if any(pattern.lower() in text.lower() for pattern in ipo_patterns):
        stock_info['is_ipo'] = True
        
        # Extract IPO details
        issue_price_pattern = r'(?:Issue Price|Price Band)[:\s]*₹?\s*([0-9,]+\.?[0-9]*)'
        issue_price_match = re.search(issue_price_pattern, text, re.IGNORECASE)
        if issue_price_match:
            stock_info['issue_price'] = float(issue_price_match.group(1).replace(',', ''))
        
        gmp_pattern = r'(?:GMP|Grey Market Premium)[:\s]*₹?\s*([0-9,]+\.?[0-9]*)'
        gmp_match = re.search(gmp_pattern, text, re.IGNORECASE)
        if gmp_match:
            stock_info['gmp'] = float(gmp_match.group(1).replace(',', ''))
    
    return stock_info

def generate_recommendations(stock_info):
    """Generate investment recommendations based on stock information"""
    recommendations = {}
    
    if not stock_info:
        return None
    
    # Main Stock Analysis
    if 'name' in stock_info and 'cmp' in stock_info:
        cmp = stock_info['cmp']
        
        # Determine action based on available metrics
        action = "Hold"
        risk_level = "Medium"
        entry_range = f"₹{cmp * 0.95:.2f} - ₹{cmp * 1.05:.2f}"
        
        if 'pe' in stock_info and 'roce' in stock_info:
            pe = stock_info['pe']
            roce = stock_info['roce']
            
            if pe < 15 and roce > 20:
                action = "Buy"
                risk_level = "Low"
                target_price = cmp * 1.15
                expected_gain = 15
            elif pe > 25 or roce < 15:
                action = "Sell"
                risk_level = "High"
                target_price = cmp * 0.85
                expected_gain = -15
            else:
                target_price = cmp * 1.08
                expected_gain = 8
        else:
            target_price = cmp * 1.10
            expected_gain = 10
        
        recommendations['main'] = {
            'stock_name': stock_info.get('name', 'Unknown'),
            'action': action,
            'entry_range': entry_range,
            'target_price': f"₹{target_price:.2f}",
            'expected_gain': f"{expected_gain}%",
            'holding_duration': "15-30 days",
            'risk_level': risk_level,
            'justification': f"Based on CMP ₹{cmp:.2f}" + 
                           (f", PE {stock_info.get('pe', 'N/A')}" if 'pe' in stock_info else "") +
                           (f", ROCE {stock_info.get('roce', 'N/A')}%" if 'roce' in stock_info else "")
        }
    
    # Penny Stock Picks
    penny_stocks = [
        {
            'name': 'Penny Stock 1',
            'reason': 'Technical breakout with volume surge',
            'entry': '₹45-50',
            'exit': '₹65-70',
            'holding': '10-15 days'
        },
        {
            'name': 'Penny Stock 2',
            'reason': 'Sector rotation play',
            'entry': '₹35-40',
            'exit': '₹55-60',
            'holding': '20-25 days'
        }
    ]
    recommendations['penny'] = penny_stocks
    
    # Mid & Large Cap Picks
    large_caps = [
        {
            'name': 'Large Cap Pick',
            'reason': 'Strong fundamentals with momentum',
            'entry': '₹1,200-1,250',
            'exit': '₹1,400-1,450',
            'holding': '30-45 days'
        },
        {
            'name': 'Mid Cap Pick',
            'reason': 'Sector leader with growth potential',
            'entry': '₹800-850',
            'exit': '₹950-1,000',
            'holding': '25-35 days'
        }
    ]
    recommendations['large_caps'] = large_caps
    
    # IPO Analysis
    if stock_info.get('is_ipo', False):
        ipo_name = stock_info.get('name', 'IPO Company')
        issue_price = stock_info.get('issue_price', 0)
        gmp = stock_info.get('gmp', 0)
        
        if gmp > 0 and issue_price > 0:
            gmp_percentage = (gmp / issue_price) * 100
            if gmp_percentage > 30:
                ipo_action = "Apply"
                investment_amount = "₹10,000-15,000"
                strategy = "Listing day exit for quick gains"
                risk = "Medium"
            elif gmp_percentage > 15:
                ipo_action = "Apply"
                investment_amount = "₹5,000-10,000"
                strategy = "Hold for 5-10 days post listing"
                risk = "Low"
            else:
                ipo_action = "Avoid"
                investment_amount = "₹0"
                strategy = "Low GMP indicates weak demand"
                risk = "High"
        else:
            ipo_action = "Apply"
            investment_amount = "₹3,000-5,000"
            strategy = "Conservative allocation, wait for listing"
            risk = "Medium"
        
        recommendations['ipo'] = {
            'company_name': ipo_name,
            'sector': 'Technology',  # Default, can be enhanced
            'action': ipo_action,
            'investment_amount': investment_amount,
            'strategy': strategy,
            'risk_level': risk,
            'gmp_summary': f"GMP: ₹{gmp:.2f}" if gmp > 0 else "GMP: Not available"
        }
    
    return recommendations

def main():
    # Header
    st.markdown("""
    <div class="header">
        <h1>📈 Shubh's Stock Agent</h1>
        <p>Your Smart Investment Advisor - Analyze Pasted Financial Summaries</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Theme toggle
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🌙 Toggle Theme" if st.session_state.dark_mode else "☀️ Toggle Theme"):
            toggle_theme()
    
    # Input section
    st.markdown("### 📥 Paste Your Stock/IPO Summary")
    st.markdown("**Copy and paste financial data from:** Screener.in, Trendlyne, Moneycontrol, NSE India, IPO GMP sites")
    
    user_input = st.text_area(
        "Financial Summary",
        height=200,
        placeholder="Paste your stock or IPO summary here...\n\nExample:\nStock: ABC Ltd\nCMP: ₹150\nPE: 18.5\nROCE: 25%\nRSI: 65"
    )
    
    if st.button("🚀 Analyze & Get Recommendations", type="primary"):
        if user_input.strip():
            with st.spinner("🔍 Analyzing your financial data..."):
                # Extract stock information
                stock_info = extract_stock_info(user_input)
                
                # Generate recommendations
                recommendations = generate_recommendations(stock_info)
                
                if recommendations:
                    st.success("✅ Analysis Complete! Here are your recommendations:")
                    
                    # A. Main Stock Analysis
                    if 'main' in recommendations:
                        st.markdown("### 📊 A. Main Stock Analysis")
                        main_rec = recommendations['main']
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown(f"""
                            <div class="metric-card">
                                <h4>📈 {main_rec['stock_name']}</h4>
                                <p><strong>Suggested Action:</strong> <span class="{main_rec['action'].lower()}">{main_rec['action']}</span></p>
                                <p><strong>Entry Price Range:</strong> {main_rec['entry_range']}</p>
                                <p><strong>Target Price:</strong> {main_rec['target_price']}</p>
                                <p><strong>Expected Gain:</strong> {main_rec['expected_gain']}</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with col2:
                            st.markdown(f"""
                            <div class="metric-card">
                                <p><strong>Holding Duration:</strong> {main_rec['holding_duration']}</p>
                                <p><strong>Risk Level:</strong> {main_rec['risk_level']}</p>
                                <p><strong>Justification:</strong> {main_rec['justification']}</p>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    # B. Penny Stock Picks
                    if 'penny' in recommendations:
                        st.markdown("### 🪙 B. Penny Stock Picks")
                        penny_col1, penny_col2 = st.columns(2)
                        
                        for i, penny in enumerate(recommendations['penny']):
                            col = penny_col1 if i == 0 else penny_col2
                            with col:
                                st.markdown(f"""
                                <div class="recommendation-card">
                                    <h4>💰 {penny['name']}</h4>
                                    <p><strong>Reason:</strong> {penny['reason']}</p>
                                    <p><strong>Entry:</strong> {penny['entry']}</p>
                                    <p><strong>Exit:</strong> {penny['exit']}</p>
                                    <p><strong>Holding:</strong> {penny['holding']}</p>
                                </div>
                                """, unsafe_allow_html=True)
                    
                    # C. Mid & Large Cap Picks
                    if 'large_caps' in recommendations:
                        st.markdown("### 💡 C. Mid & Large Cap Picks")
                        cap_col1, cap_col2 = st.columns(2)
                        
                        for i, cap in enumerate(recommendations['large_caps']):
                            col = cap_col1 if i == 0 else cap_col2
                            with col:
                                st.markdown(f"""
                                <div class="recommendation-card">
                                    <h4>🏢 {cap['name']}</h4>
                                    <p><strong>Reason:</strong> {cap['reason']}</p>
                                    <p><strong>Entry:</strong> {cap['entry']}</p>
                                    <p><strong>Exit:</strong> {cap['exit']}</p>
                                    <p><strong>Holding:</strong> {cap['holding']}</p>
                                </div>
                                """, unsafe_allow_html=True)
                    
                    # D. IPO Investment Suggestion
                    if 'ipo' in recommendations:
                        st.markdown("### 🆕 D. IPO Investment Suggestion")
                        ipo_rec = recommendations['ipo']
                        
                        st.markdown(f"""
                        <div class="recommendation-card">
                            <h4>🎯 {ipo_rec['company_name']}</h4>
                            <p><strong>Sector:</strong> {ipo_rec['sector']}</strong></p>
                            <p><strong>Suggest:</strong> <span class="{ipo_rec['action'].lower()}">{ipo_rec['action']}</span></p>
                            <p><strong>Investment Amount:</strong> {ipo_rec['investment_amount']}</p>
                            <p><strong>Strategy:</strong> {ipo_rec['strategy']}</p>
                            <p><strong>Risk Level:</strong> {ipo_rec['risk_level']}</p>
                            <p><strong>IPO GMP Summary:</strong> {ipo_rec['gmp_summary']}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Export option
                    st.markdown("### 📤 Export Recommendations")
                    if st.button("💾 Export as CSV"):
                        # Create export data
                        export_data = []
                        if 'main' in recommendations:
                            export_data.append({
                                'Type': 'Main Stock',
                                'Name': recommendations['main']['stock_name'],
                                'Action': recommendations['main']['action'],
                                'Entry': recommendations['main']['entry_range'],
                                'Target': recommendations['main']['target_price'],
                                'Gain': recommendations['main']['expected_gain']
                            })
                        
                        if 'penny' in recommendations:
                            for penny in recommendations['penny']:
                                export_data.append({
                                    'Type': 'Penny Stock',
                                    'Name': penny['name'],
                                    'Action': 'Buy',
                                    'Entry': penny['entry'],
                                    'Target': penny['exit'],
                                    'Gain': 'N/A'
                                })
                        
                        if 'large_caps' in recommendations:
                            for cap in recommendations['large_caps']:
                                export_data.append({
                                    'Type': 'Large/Mid Cap',
                                    'Name': cap['name'],
                                    'Action': 'Buy',
                                    'Entry': cap['entry'],
                                    'Target': cap['exit'],
                                    'Gain': 'N/A'
                                })
                        
                        if 'ipo' in recommendations:
                            export_data.append({
                                'Type': 'IPO',
                                'Name': recommendations['ipo']['company_name'],
                                'Action': recommendations['ipo']['action'],
                                'Entry': 'Issue Price',
                                'Target': 'Listing',
                                'Gain': 'N/A'
                            })
                        
                        df = pd.DataFrame(export_data)
                        csv = df.to_csv(index=False)
                        st.download_button(
                            label="📥 Download CSV",
                            data=csv,
                            file_name=f"shubh_stock_recommendations_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                            mime="text/csv"
                        )
                
                else:
                    st.warning("⚠️ Unable to extract sufficient information from the pasted text.")
                    st.info("💡 Please paste a complete stock or IPO summary with details like stock name, CMP, PE ratio, ROCE, etc.")
        else:
            st.error("❌ Please paste some financial data to analyze.")
    
    # Footer
    st.markdown("---")
    st.markdown("📈 Come back tomorrow for fresh picks! 🚀📊")
    
    # Sidebar with additional info
    with st.sidebar:
        st.markdown("### 📚 How to Use")
        st.markdown("""
        1. **Copy** financial summary from any stock website
        2. **Paste** it in the text area above
        3. **Click** Analyze button
        4. **Get** instant investment recommendations
        """)
        
        st.markdown("### 🔍 What We Analyze")
        st.markdown("""
        - Stock name & CMP
        - PE ratio & ROCE
        - RSI & technical indicators
        - Sales & financial metrics
        - IPO details & GMP
        """)
        
        st.markdown("### ⚠️ Disclaimer")
        st.markdown("""
        This is for educational purposes only. 
        Always do your own research before investing.
        Past performance doesn't guarantee future results.
        """)

if __name__ == "__main__":
    main()
