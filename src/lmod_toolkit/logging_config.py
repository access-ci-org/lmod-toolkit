import logging.config

PKG = __name__.split(".")[0]  # "mypkg"

def configure_logging( log_level=logging.WARNING, log_file=None ):
    handlers = {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'std',
            'level': log_level,
            }
        }
    if log_file:
        # ensure file log level is at least INFO
        file_log_level = logging.INFO
        if log_level == logging.DEBUG:
            file_log_level = logging.DEBUG
        handlers['file'] = {
            'class': 'logging.handlers.RotatingFileHandler',
            'formatter': 'std',
            'filename': log_file,
            'level': file_log_level,
            'mode': 'a',
            'encoding': 'utf-8',
            'maxBytes': 10485760, #10MB
            'backupCount': 5,
            }

    logging.config.dictConfig( {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'std': {
                'format': '{asctime} {levelname} {name}.{funcName}[{lineno}] {message}',
                'style': '{',
                },
            },
        'handlers': handlers,
        'loggers': {
            PKG: {
                'level': 'DEBUG', # let handlers decide what to show
                'handlers': list(handlers),
                'propogate': False,
                },
            },
        }
    )
