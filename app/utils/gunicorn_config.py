from app.utils.constants import configs, APP_ENV

workers = configs[APP_ENV]['WORKERS']
host = '0.0.0.0'
port = 8080
worker_class = 'gthread'
bind = f'{host}:{port}'
loglevel = 'info'
accesslog = '-'
errorlog = '-'