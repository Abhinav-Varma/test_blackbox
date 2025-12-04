import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Fetch your project src path
project_path = os.getenv("BLACKBOX_PATH")
if not project_path:
    raise RuntimeError("Missing BLACKBOX_PATH in .env file")

# Add path to sys.path so imports work everywhere
if project_path not in sys.path:
    sys.path.insert(0, project_path)

from src.blackbox.cli import main

if __name__ == "__main__":
    main()
