import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "dev-secret")
    USE_IBM = os.getenv("USE_IBM", "false").lower() == "true"
    IBM_WATSONX_URL = os.getenv("IBM_WATSONX_URL", "")
    IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID", "")
    IBM_API_KEY = os.getenv("IBM_API_KEY", "")
    IBM_MODEL_ID = os.getenv("IBM_MODEL_ID", "ibm/granite-3-2-8b-instruct")
