import logging
import os

logging.basicConfig(
    format='%(asctime)s - %(filename)s:%(lineno)s - %(funcName)s(): %(message)s',
    level=logging.INFO
)

APP_ENV = os.environ.get('APP_ENV', 'LOCAL').upper()

configs = {
    'PROD': {
        "WORKERS": 5
    },
    'QA': {
        "WORKERS": 3
    },
    'LOCAL': {
        "WORKERS": 2
    }
}