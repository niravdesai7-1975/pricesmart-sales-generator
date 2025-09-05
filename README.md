# 🏪 PriceSmart Sales Data Generator & SageMaker Demo

A comprehensive retail sales data generation tool specifically designed for PriceSmart warehouse club locations across Central America, with an interactive Streamlit demo and SageMaker integration capabilities.

## 🌟 Features

### 📊 Data Generation
- **Real PriceSmart Store Locations**: 5 actual PriceSmart stores across El Salvador and Guatemala
- **Realistic Sales Data**: 36,600+ records with seasonal patterns, promotions, and store-specific characteristics
- **Multiple Data Views**: Daily sales, product performance, store performance, and category analysis
- **Export Capabilities**: CSV and JSON formats for easy integration

### 🎯 Store Locations
- **PS_SanSalvador_Tutunichapa** - San Salvador, El Salvador (Large)
- **PS_AntiguoCuscatlan_Pepeto** - Antiguo Cuscatlán, El Salvador (Medium)
- **PS_SantaAna_Centro** - Santa Ana, El Salvador (Large)
- **PS_SanMiguel_Norte** - San Miguel, El Salvador (Medium)
- **PS_Guatemala_Zona10** - Guatemala City, Guatemala (Large)

### 🚀 Interactive Demo
- **Streamlit Web Application**: Interactive dashboard with real-time data visualization
- **Daily Sales Prediction**: Enhanced with store location information
- **Product Performance Analysis**: Category and brand performance metrics
- **Store Performance Comparison**: Revenue and sales analysis across locations
- **Export Functionality**: Download generated data and predictions

### 🤖 SageMaker Integration
- **Prediction Samples**: Ready-to-use JSON payloads for ML models
- **Feature Engineering**: Comprehensive feature sets for training
- **Model Testing**: Sample data for testing prediction endpoints

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd sagemaker-endpoint-tool

# Install dependencies
pip install -r requirements.txt

# Generate sample data
python3 retail_sales_data.py
```

## 🚀 Quick Start

### 1. Generate Data
```bash
python3 retail_sales_data.py
```

### 2. Run Interactive Demo
```bash
python3 run_demo.py
```
Open http://localhost:8501 in your browser

### 3. Use with SageMaker
```bash
python3 main.py
```

## 📁 Project Structure

```
sagemaker-endpoint-tool/
├── retail_sales_data.py          # Main data generation script
├── retail_sales_demo_app.py      # Streamlit web application
├── run_demo.py                   # Demo launcher
├── main.py                       # SageMaker agent
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── .gitignore                   # Git ignore rules
```

## 📊 Generated Data Files

- `retail_sales_historical.csv` - Complete historical sales data
- `retail_sales_daily_sales.csv` - Daily aggregated sales
- `retail_sales_product_performance.csv` - Product performance metrics
- `retail_sales_store_performance.csv` - Store performance metrics
- `retail_sales_category_performance.csv` - Category analysis
- `retail_prediction_samples.json` - Sample prediction payloads

## 🎯 Usage Examples

### Data Generation
```python
from retail_sales_data import generate_retail_sales_data, create_prediction_datasets

# Generate data
df = generate_retail_sales_data(num_days=365, num_products=20)

# Create prediction datasets
datasets = create_prediction_datasets(df)
```

### SageMaker Integration
```python
# Load prediction samples
import json
with open('retail_prediction_samples.json', 'r') as f:
    samples = json.load(f)

# Use with your SageMaker endpoint
prediction_payload = samples['daily_sales_prediction']['prediction_payload']
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file with your SageMaker configuration:
```
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_REGION=us-east-1
SAGEMAKER_ENDPOINT_NAME=your_endpoint_name
```

## 📈 Data Features

### Sales Patterns
- **Seasonal Effects**: Holiday season peaks, summer trends
- **Day-of-Week Patterns**: Weekend vs weekday variations
- **Store Size Impact**: Large stores generate more revenue
- **Promotion Tracking**: Random promotions with discount analysis

### Product Categories
- Electronics, Clothing, Home, Sports, Books, Beauty, Toys, Food
- Realistic pricing based on category
- Brand variations and performance tracking

### Store Characteristics
- **Location-based Performance**: Urban vs suburban patterns
- **Size Categories**: Small, Medium, Large store classifications
- **Regional Variations**: Country-specific sales patterns

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For questions or support, please open an issue in the GitHub repository.

## 🙏 Acknowledgments

- PriceSmart for providing inspiration for realistic retail data
- Streamlit for the amazing web application framework
- AWS SageMaker for ML integration capabilities

---

**Made with ❤️ for retail analytics and machine learning**