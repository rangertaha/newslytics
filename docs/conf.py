import os
import sys
from importlib.metadata import version as dist_version
from pathlib import Path

import django

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'newslytics.settings')
django.setup()

project = 'newslytics'
author = 'Rangertaha'
copyright = '2017, Rangertaha'
release = dist_version('newslytics')
version = release

extensions = [
    'myst_parser',
    'sphinx.ext.autodoc',
    'sphinx.ext.intersphinx',
    'sphinx.ext.napoleon',
]

source_suffix = {'.rst': 'restructuredtext', '.md': 'markdown'}
exclude_patterns = ['_build']

html_theme = 'furo'
html_title = f'newslytics {release}'

autodoc_member_order = 'bysource'
autodoc_default_options = {'members': True}

intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
    'django': (
        'https://docs.djangoproject.com/en/5.2/',
        'https://docs.djangoproject.com/en/5.2/_objects/',
    ),
}

myst_heading_anchors = 3
