# 🛍️ DB Inquiry - Retail Database Q&A System

An intelligent retail inventory management system that allows users to query their database using natural language questions. Built with LangChain, Google's Generative AI, and Streamlit.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-latest-red.svg)
![LangChain](https://img.shields.io/badge/langchain-latest-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

- **Natural Language Queries**: Ask questions in plain English about your inventory
- **AI-Powered SQL Generation**: Automatically generates and executes SQL queries
- **Few-Shot Learning**: Uses pre-trained examples for better query understanding
- **Real-time Results**: Instant answers to your business questions
- **Beautiful UI**: Clean and intuitive Streamlit interface
- **Query History**: Keep track of your recent queries
- **Error Handling**: Comprehensive error handling and logging

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- MySQL database with retail inventory data
- Google AI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/DBInquery.git
   cd DBInquery
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` file with your configurations:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   DB_USER=your_db_user
   DB_PASSWORD=your_db_password
   DB_HOST=localhost
   DB_NAME=db_tshirts
   ```

4. **Run the application**
   ```bash
   streamlit run main.py
   ```

## 📊 Database Schema

The system expects a MySQL database with the following structure:

### T-Shirts Table
```sql
CREATE TABLE t_shirts (
    t_shirt_id INT PRIMARY KEY,
    brand VARCHAR(100),
    color VARCHAR(50),
    size VARCHAR(10),
    price DECIMAL(10,2),
    stock_quantity INT
);
```

### Discounts Table (Optional)
```sql
CREATE TABLE discounts (
    t_shirt_id INT,
    pct_discount DECIMAL(5,2),
    FOREIGN KEY (t_shirt_id) REFERENCES t_shirts(t_shirt_id)
);
```

## 💬 Example Questions

Here are some example questions you can ask:

- "How many Nike t-shirts do we have in stock?"
- "What's the total value of all medium size t-shirts?"
- "How many white Levi's shirts do we have?"
- "If we sell all Levi's t-shirts today with discounts, how much revenue will we generate?"
- "What's the total inventory value for XS size t-shirts?"

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Streamlit UI  │────│  LangChain Core  │────│  MySQL Database │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         │              ┌─────────────────┐              │
         └──────────────│  Google AI API  │──────────────┘
                        └─────────────────┘
```

### Components

- **Streamlit Frontend**: User interface for asking questions
- **LangChain Core**: Handles natural language processing and SQL generation
- **Google Generative AI**: Powers the language understanding and generation
- **Few-Shot Learning**: Uses example Q&A pairs to improve accuracy
- **Vector Database**: Semantic similarity search for better example selection

## 📁 Project Structure

```
DBInquery/
├── main.py                 # Streamlit application entry point
├── langchain_helper.py     # Core LangChain functionality
├── few_shots.py           # Training examples for few-shot learning
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore file
├── README.md             # This file
├── CSV/
│   └── T-shirts.csv      # Sample data
└── Database/
    └── Retail_Database.sql # Database schema
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GOOGLE_API_KEY` | Google AI API key | Required |
| `DB_USER` | Database username | `root` |
| `DB_PASSWORD` | Database password | Required |
| `DB_HOST` | Database host | `localhost` |
| `DB_NAME` | Database name | `db_tshirts` |
| `DEBUG` | Enable debug mode | `False` |
| `LOG_LEVEL` | Logging level | `INFO` |

### Model Configuration

The system uses Google's `text-bison-001` model with the following settings:
- Temperature: 0.2 (for consistent results)
- Max results: 10 (can be configured)
- Similarity examples: 2 (for few-shot learning)

## 🔧 Development

### Running in Development Mode

1. Set `DEBUG=True` in your `.env` file
2. Run with verbose logging:
   ```bash
   streamlit run main.py --logger.level=debug
   ```

### Adding New Examples

To improve the AI's understanding, add new question-answer pairs to `few_shots.py`:

```python
{
    'Question': "Your new question here",
    'SQLQuery': "SELECT * FROM t_shirts WHERE condition",
    'SQLResult': "Result of the SQL query",
    'Answer': "Expected answer"
}
```

### Testing

Run the few-shots validation:
```bash
python few_shots.py
```

## 🚨 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Check your database credentials in `.env`
   - Ensure MySQL server is running
   - Verify database and table exist

2. **API Key Error**
   - Verify your Google AI API key is correct
   - Check API quota and billing
   - Ensure the key has proper permissions

3. **Import Errors**
   - Install all requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

### Logging

The application creates detailed logs in `app.log`. Check this file for debugging information.

## 📈 Performance Tips

- Use specific questions for better results
- The system works best with inventory-related queries
- Complex joins and calculations are supported
- Cache is used for better performance

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Links

- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [Google AI Documentation](https://ai.google.dev/)

## 👨‍💻 Author

Built with ❤️ by [Your Name]

---

⭐ If you found this project helpful, please give it a star on GitHub!
