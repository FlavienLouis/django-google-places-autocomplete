"""
Google Places Address form field for Django.
"""

from django import forms

from .widgets import GooglePlacesAutocompleteWidget


class GooglePlacesAddressField(forms.CharField):
    """
    Form field with Google Places Autocomplete widget.
    Use for address inputs that should offer Google Places suggestions.
    """

    def __init__(self, country_restriction='ca', *args, **kwargs):
        kwargs.setdefault(
            'widget',
            GooglePlacesAutocompleteWidget(country_restriction=country_restriction),
        )
        super().__init__(*args, **kwargs)
