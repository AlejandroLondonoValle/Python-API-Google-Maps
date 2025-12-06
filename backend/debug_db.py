import sys
import os
sys.path.append(os.getcwd())

from app.database import engine, Base
from app.models import Lugar
import traceback

try:
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created.")
except Exception:
    traceback.print_exc()
