import logging
import os

from dotenv import load_dotenv

from server.utils.trello_api import TrelloClient

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()


# Initialize Trello client and service
client = None
try:
    api_key = os.getenv("TRELLO_API_KEY", "test_api_key")
    token = os.getenv("TRELLO_TOKEN", "test_token")
    if not api_key or not token:
        raise ValueError(
            "TRELLO_API_KEY and TRELLO_TOKEN must be set in environment variables"
        )
    client = TrelloClient(api_key=api_key, token=token)
    logger.info("Trello client and service initialized successfully")
except Exception as e:
    logger.warning(f"Failed to initialize Trello client (using test values): {str(e)}")
    # Use test values for MCP testing
    client = TrelloClient(api_key="test_api_key", token="test_token")
    logger.info("Trello client initialized with test values")


# Add a prompt for common Trello operations
def trello_help() -> str:
    """Provides help information about available Trello operations."""
    return """
    Available Trello Operations:
    1. Board Operations:
       - Get a specific board
       - List all boards
       - Get board labels
       - Add label to a board
    2. List Operations:
       - Get a specific list
       - List all lists in a board
       - Create a new list
       - Update a list's name
       - Archive a list
    3. Card Operations:
       - Get a specific card
       - List all cards in a list
       - Create a new card
       - Update a card's attributes
       - Delete a card
    4. Checklist Operations:
       - Get a specific checklist
       - List all checklists in a card
       - Create a new checklist
       - Update a checklist
       - Delete a checklist
       - Add checkitem to checklist
       - Update checkitem
       - Delete checkitem
    """