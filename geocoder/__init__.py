"""
geocoder modules and API

.. autosummary::
    :toctree:

    api
    geocoding
    wsgi
"""
from geocoder.geocoding import search

__version__ = "3.0.0"

find = search.position
near = search.reverse
