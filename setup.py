"""
Setup script for django-google-places-autocomplete.
"""

import setuptools

from django_google_places_autocomplete import __version__, __project__

setuptools.setup(
    name=__project__,
    version=__version__,
    author='BSDQ',
    author_email='info@bsdq.org',
    description='Django widget and field for Google Places Autocomplete (address autofill)',
    long_description=open('README.md', 'r', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/bsdq/django-google-places-autocomplete',
    packages=setuptools.find_packages(),
    include_package_data=True,
    package_data={
        'django_google_places_autocomplete': [
            'static/django_google_places_autocomplete/js/*.js',
        ],
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Framework :: Django',
        'Framework :: Django :: 2.2',
        'Framework :: Django :: 3.2',
        'Framework :: Django :: 4.0',
        'Framework :: Django :: 4.1',
        'Framework :: Django :: 4.2',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: BSD License',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Internet :: WWW/HTTP',
    ],
    python_requires='>=3.7',
    install_requires=[
        'Django>=2.2',
    ],
)
