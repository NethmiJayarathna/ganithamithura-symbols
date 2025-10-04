import os
import sys
from dotenv import load_dotenv
import logging

# Add src to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.database import get_db_connection, get_database, get_collection
from config.database_config import Collections

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def test_database_connection():
    """Test MongoDB connection"""
    load_dotenv()

    db_connection = get_db_connection()

    if db_connection.connect():
        print("✅ Successfully connected to MongoDB")
        return True
    else:
        print("❌ Failed to connect to MongoDB")
        return False


def main():
    """Main function to test database connection"""
    test_database_connection()


if __name__ == "__main__":
    main()