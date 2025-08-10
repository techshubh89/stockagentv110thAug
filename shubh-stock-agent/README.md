# 📈 Shubh's Stock Agent

**Your Smart Investment Advisor - Analyze Pasted Financial Summaries**

A powerful Streamlit-based dashboard that analyzes pasted stock and IPO summaries to provide intelligent investment recommendations.

## 🎯 Features

### 📊 Main Stock Analysis
- **Stock Name** identification
- **Suggested Action**: Buy / Sell / Hold
- **Entry Price Range** recommendations
- **Target Price** for 1-30 day window
- **Expected % Gain** calculations
- **Holding Duration** suggestions
- **Risk Level** assessment (Low/Medium/High)
- **Justification** based on financial metrics

### 🪙 Penny Stock Picks
- 2 curated penny stock recommendations
- Entry/exit price guidance
- Holding period suggestions
- Risk-reward analysis

### 💡 Mid & Large Cap Picks
- Stable short-term investment opportunities
- Momentum and breakout analysis
- Fundamental strength evaluation

### 🆕 IPO Investment Suggestions
- IPO company analysis
- GMP (Grey Market Premium) evaluation
- Investment amount recommendations
- Listing strategy guidance

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download** the project files
2. **Navigate** to the project directory:
   ```bash
   cd shubh-stock-agent
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   streamlit run app.py
   ```

5. **Open your browser** and navigate to the displayed URL (usually `http://localhost:8501`)

## 📥 How to Use

### 1. Copy Financial Data
Copy stock or IPO summaries from financial websites such as:
- **Screener.in**
- **Trendlyne**
- **Moneycontrol**
- **NSE India**
- **IPO GMP sites**

### 2. Paste and Analyze
- Paste the copied financial data into the text area
- Click "🚀 Analyze & Get Recommendations"
- Get instant investment insights

### 3. Review Recommendations
The system provides comprehensive analysis in four sections:
- **A. Main Stock Analysis** - Your primary stock evaluation
- **B. Penny Stock Picks** - Small-cap opportunities
- **C. Mid & Large Cap Picks** - Stable investments
- **D. IPO Suggestions** - New listing opportunities

### 4. Export Results
Download your recommendations as a CSV file for future reference.

## 📊 Input Format Examples

### Stock Summary Example:
```
Stock: ABC Ltd
CMP: ₹150
PE: 18.5
ROCE: 25%
RSI: 65
Sales: 500 Cr
```

### IPO Summary Example:
```
Company: XYZ Technologies
IPO Price: ₹500
GMP: ₹75
Sector: Technology
```

## 🔍 What Gets Analyzed

The system automatically extracts and analyzes:
- **Stock/Company Name**
- **Current Market Price (CMP)**
- **Price-to-Earnings (PE) Ratio**
- **Return on Capital Employed (ROCE)**
- **Relative Strength Index (RSI)**
- **Sales/Revenue figures**
- **IPO details and GMP**

## 🎨 UI Features

- **Dark Mode** by default with light mode toggle
- **Responsive design** for all screen sizes
- **Clean, modern interface** with intuitive navigation
- **Export functionality** for recommendations
- **Comprehensive sidebar** with usage instructions

## ⚠️ Important Disclaimers

- **Educational Purpose Only**: This tool is designed for educational and informational purposes
- **Not Financial Advice**: Always conduct your own research before making investment decisions
- **Risk Warning**: All investments carry risk; past performance doesn't guarantee future results
- **Professional Consultation**: Consider consulting with qualified financial advisors

## 🛠️ Technical Details

- **Framework**: Streamlit
- **Language**: Python 3.8+
- **Dependencies**: pandas, numpy
- **Pattern Matching**: Regular expressions for data extraction
- **Data Processing**: Automated financial metric analysis

## 🔧 Customization

The application can be easily customized by modifying:
- **Risk thresholds** in the recommendation algorithm
- **Pattern matching** for different data formats
- **UI styling** and color schemes
- **Additional financial metrics** for analysis

## 📈 Future Enhancements

- **Real-time market data** integration
- **Portfolio tracking** capabilities
- **Advanced technical indicators**
- **Sector-specific analysis**
- **Machine learning** for improved predictions

## 🤝 Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting new features
- Improving the analysis algorithms
- Enhancing the user interface

## 📞 Support

For questions or support, please refer to the application's built-in help section or create an issue in the project repository.

---

**📈 Come back tomorrow for fresh picks! 🚀📊**

*Built with ❤️ by Subhadeep Mukherjee*
