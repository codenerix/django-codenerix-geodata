"""URLconf for the test suite: the package's URLs, so the checks resolve them."""

from django.urls import include, path

urlpatterns = [
    path("geodata/", include("codenerix_geodata.urls")),
]
