"""
Google Places Autocomplete widget for Django forms.
"""

from django import forms
from django.conf import settings


def _get_places_api_key():
    """Return the Google Places API key from settings."""
    return getattr(settings, 'GOOGLE_PLACES_API_KEY', '')


def _get_places_script_url():
    """Build the Google Maps/Places API script URL with API key."""
    api_key = _get_places_api_key()
    if not api_key:
        return None
    lang = getattr(settings, 'LANGUAGE_CODE', 'en')[:2]
    return (
        f'https://maps.googleapis.com/maps/api/js?key={api_key}'
        f'&libraries=places&language={lang}'
    )


class GooglePlacesAutocompleteWidget(forms.TextInput):
    """
    Widget that adds Google Places Autocomplete to address fields.
    Requires GOOGLE_PLACES_API_KEY in Django settings.
    """

    def __init__(self, country_restriction=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.country_restriction = country_restriction if country_restriction is not None else 'ca'

    def build_attrs(self, base_attrs, extra_attrs=None):
        attrs = super().build_attrs(base_attrs, extra_attrs)
        attrs['data-google-places'] = 'true'
        attrs['data-country-restriction'] = self.country_restriction or ''
        attrs['autocomplete'] = 'off'  # Disable browser autocomplete; use Places instead
        return attrs

    @property
    def media(self):
        script_url = _get_places_script_url()
        js = [script_url] if script_url else []
        js.append('django_google_places_autocomplete/js/google-places-autocomplete.js')
        return forms.Media(js=js)
