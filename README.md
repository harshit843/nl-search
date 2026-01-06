# Natural Language Search Interface

A powerful natural language search system that enables users to query relational databases using plain English. Despite the directory name suggesting PostgreSQL, this implementation uses SQLite for simplicity and FAISS for efficient semantic search.

## 🚀 Overview

This project demonstrates an intelligent search interface that bridges the gap between natural language queries and structured database operations. Users can ask questions like "employees in engineering" or "products similar to mouse" and receive relevant results through a combination of traditional SQL queries and modern vector similarity search.

The system intelligently routes queries to appropriate search methods:
- **SQL Search**: For structured queries about employees and departments
- **Vector Search**: For semantic similarity matching on products

## ✨ Features

- **Natural Language Processing**: Understands plain English queries about employees and products
- **Dual Search Modes**: Combines traditional SQL queries with AI-powered vector search
- **Department-based Employee Search**: Find employees by department with simple queries
- **Semantic Product Similarity**: Discover similar products using vector embeddings
- **Offline & Free Embeddings**: Uses local SentenceTransformers models (no API costs)
- **Modular Architecture**: Clean separation of concerns for easy extension
- **Streamlit UI**: Simple, responsive web interface for query input and results display
- **SQLite Backend**: Lightweight, file-based database for easy deployment

## 🏗️ Architecture

```
User Query → Query Router → SQL Search / Vector Search → Results UI
```

### Components

- **Query Router** (`search/query_router.py`): Analyzes queries and routes to appropriate search method
- **SQL Search** (`search/sql_search.py`): Handles structured queries for employees/departments
- **Vector Search** (`search/vector_search.py`): Performs semantic similarity search on products
- **Embeddings** (`embeddings/embed_products.py`): Generates and manages FAISS vector indices
- **Database Layer** (`db/`): SQLite connection and schema management
- **UI** (`app.py`): Streamlit application for user interaction

## 🛠️ Tech Stack

- **Python 3.8+**
- **SQLite**: Relational database for structured data
- **FAISS**: Efficient similarity search and clustering
- **SentenceTransformers**: Free, local text embeddings
- **Streamlit**: Web app framework for data applications
- **NumPy**: Numerical computing for vector operations

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd nl-search-postgres  # Note: Uses SQLite, not PostgreSQL
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database**
   ```bash
   python db/seed_data.py
   ```

5. **Generate embeddings**
   ```bash
   python -m embeddings.embed_products
   ```

6. **Launch the application**
   ```bash
   streamlit run app.py
   ```

The application will be available at `http://localhost:8501`

## 🎯 Usage

### Query Examples

**Employee Search:**
- "employees in engineering"
- "staff in HR"
- "who works in sales"

**Product Similarity:**
- "products similar to mouse"
- "items like laptop"
- "find products related to keyboard"

### Interface

1. Open the Streamlit app in your browser
2. Enter your natural language query in the text input
3. Click "Search" to get results
4. View results in the table format

## 📁 Project Structure

```
nl-search-postgres/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── test.py               # Environment test script
├── README.md             # Project documentation
├── .gitignore            # Git ignore rules
├── data/                 # Data storage directory
│   ├── app.db           # SQLite database
│   ├── faiss.index      # FAISS vector index
│   └── product_ids.npy  # Product ID mappings
├── db/                   # Database layer
│   ├── __init__.py
│   ├── connection.py    # Database connection utilities
│   ├── database.py      # Core database functions
│   ├── schema.sql       # Database schema
│   └── seed_data.py     # Sample data initialization
├── embeddings/           # Vector embeddings module
│   ├── __init__.py
│   └── embed_products.py # Product embedding generation
├── search/               # Search functionality
│   ├── __init__.py
│   ├── query_router.py   # Query routing logic
│   ├── sql_search.py     # SQL-based search
│   └── vector_search.py  # Vector similarity search
├── tests/                # Test suite
│   ├── test_db.py       # Database tests
│   ├── test_sql.py      # SQL search tests
│   └── test_vector.py   # Vector search tests
└── utils/                # Utility functions
    └── text_utils.py     # Text processing utilities
```

## 🔧 Configuration

### Database
- SQLite database stored in `data/app.db`
- Schema defined in `db/schema.sql`
- Sample data in `db/seed_data.py`

### Embeddings
- Model: `all-MiniLM-L6-v2` (free, local)
- Index stored in `data/faiss.index`
- Product mappings in `data/product_ids.npy`

## 🧪 Testing

Run the test suite:
```bash
python -m pytest tests/
```

Individual test files:
- `tests/test_db.py`: Database connectivity tests
- `tests/test_sql.py`: SQL search functionality
- `tests/test_vector.py`: Vector search accuracy

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [FAISS](https://github.com/facebookresearch/faiss) for efficient similarity search
- [SentenceTransformers](https://www.sbert.net/) for text embeddings
- [Streamlit](https://streamlit.io/) for the web interface
- SQLite for reliable, embedded database functionality
