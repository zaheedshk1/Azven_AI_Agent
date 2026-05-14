import os

# Project Root
# Since this is in config/settings/__init__.py, we need to go up 3 levels to reach root?
# No, config is at root. config/settings/__init__.py is 2 levels deep from root.
# __file__ is config/settings/__init__.py
# os.path.dirname(__file__) is config/settings
# os.path.dirname(os.path.dirname(__file__)) is config
# os.path.dirname(os.path.dirname(os.path.dirname(__file__))) is root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Database Settings
DB_PATH = os.path.join(BASE_DIR, "backend", "db", "validation.db")

# Logging Settings
LOG_DIR = os.path.join(BASE_DIR, "backend", "logs")
VALIDATION_LOG_FILE = os.path.join(LOG_DIR, "validation_log.json")
ERROR_LOG_FILE = os.path.join(LOG_DIR, "error_log.json")

# API Settings
API_VERSION = "v1"
API_PREFIX = "/api/v1"

# Agent Settings
ENABLED_AGENTS = ["validation", "rule", "audit", "history", "mep", "cost"]
