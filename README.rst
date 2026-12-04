========================
django-codenerix-geodata
========================

|pypi| |ci| |quality| |python| |django| |license| |changelog|

.. |pypi| image:: https://img.shields.io/pypi/v/django-codenerix-geodata?color=blue
    :target: https://pypi.org/project/django-codenerix-geodata/
    :alt: PyPI
.. |ci| image:: https://github.com/codenerix/django-codenerix-geodata/actions/workflows/ci.yml/badge.svg
    :target: https://github.com/codenerix/django-codenerix-geodata/actions/workflows/ci.yml
    :alt: CI
.. |quality| image:: https://sonarcloud.io/api/project_badges/measure?project=codenerix_django-codenerix-geodata&metric=alert_status
    :target: https://sonarcloud.io/summary/new_code?id=codenerix_django-codenerix-geodata
    :alt: Quality Gate
.. |python| image:: https://img.shields.io/pypi/pyversions/django-codenerix-geodata
    :target: https://pypi.org/project/django-codenerix-geodata/
    :alt: Python versions
.. |django| image:: https://img.shields.io/badge/Django-5.2%20%7C%206.0%20%7C%206.1-092E20?logo=django&logoColor=white
    :target: https://www.djangoproject.com/
    :alt: Django
.. |license| image:: https://img.shields.io/badge/license-Apache%202.0-yellow
    :target: https://opensource.org/license/apache-2.0
    :alt: License: Apache 2.0
.. |changelog| image:: https://img.shields.io/badge/changelog-CHANGELOG-orange.svg
    :target: https://github.com/codenerix/django-codenerix-geodata/blob/master/CHANGELOG
    :alt: Changelog

Codenerix Geodata is a module that enables `CODENERIX <https://www.codenerix.com/>`_ to work with Geographical data. It includes models for geolocation (Continents, Countries, Regions, cities, time zones, etc) and data gotten from https://www.maxmind.com/

.. image:: https://github.com/codenerix/django-codenerix/raw/master/codenerix/static/codenerix/img/codenerix.png
    :target: https://www.codenerix.com
    :alt: Try our demo with Codenerix Cloud

****
Demo
****

You can have a look to our demos online:

* `CODENERIX Simple Agenda DEMO <http://demo.codenerix.com>`_.
* `CODENERIX Full ERP DEMO <https://erp.codenerix.com>`_.

You can find some working examples in GITHUB at `django-codenerix-examples <https://github.com/codenerix/django-codenerix-examples>`_ project.

**********
Quickstart
**********

1. Install this package::

    For python 2: sudo pip2 install django-codenerix-geodata
    For python 3: sudo pip3 install django-codenerix-geodata

2. Add "codenerix_geodata" to your INSTALLED_APPS setting like this::

    INSTALLED_APPS = [
        ...
        'codenerix_geodata',
    ]

3. Add the param in setting:
	# list of languages available for the translation of the content of the models
	LANGUAGES_DATABASES = ['ES', 'EN']

4. Since Codenerix Geodata is a library, you only need to import its parts into your project and use them.

*************
Documentation
*************

Coming soon... do you help us?

You can get in touch with us `here <https://codenerix.com/contact/>`_.


*******
Credits
*******

The geographical data are offered by `Maxmind <https://www.maxmind.com/>`_, which is made available under Creative Commons Attribution 3.0
