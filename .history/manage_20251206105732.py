#!/usr/bin/env python
import os
import sys

if __name__ == '__main__':
    # Исправление проблемы с кодировкой для Windows
    import locale
    if sys.platform == 'win32':
        locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'website.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)
