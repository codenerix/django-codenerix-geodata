"""Smoke tests: the app loads, the checks pass, every module imports, the
catalogs compile and match the shipped .mo files, and the data files the
populate_geodata command reads are present and readable."""

import bz2
import importlib
import pkgutil
import shutil
import subprocess
from pathlib import Path

import pytest
from django.apps import apps
from django.core.management import call_command

import codenerix_geodata
from codenerix_geodata.management.commands import populate_geodata

PACKAGE_DIR = Path(codenerix_geodata.__file__).parent

# What the package ships today: the catalogs added in 4.0.8 and the MaxMind
# GeoLite2 extracts read by populate_geodata
CATALOG_LANGUAGES = ["en", "es"]
DATA_FILES = [
    "GeoLite2-City-Locations-en.csv.bz2",
    "GeoLite2-City-Locations-es.csv.bz2",
    "GeoLite2-Country-Locations-en.csv.bz2",
    "GeoLite2-Country-Locations-es.csv.bz2",
]

needs_gettext = pytest.mark.skipif(
    shutil.which("msgfmt") is None or shutil.which("msgunfmt") is None,
    reason="gettext (msgfmt, msgunfmt) not installed",
)


def _modules() -> list[str]:
    infos = pkgutil.walk_packages([str(PACKAGE_DIR)], prefix="codenerix_geodata.")
    return sorted(info.name for info in infos)


def _catalogs() -> list[Path]:
    return sorted(PACKAGE_DIR.glob("locale/*/LC_MESSAGES/*.po"))


def _messages(mo: Path) -> str:
    # msgunfmt output without its first entry, the header, whose dates and
    # generator fields differ between gettext versions
    out = subprocess.run(["msgunfmt", str(mo)], check=True, capture_output=True, text=True).stdout
    return out.split("\n\n", 1)[1] if "\n\n" in out else ""


def test_app_is_installed() -> None:
    assert apps.get_app_config("codenerix_geodata").name == "codenerix_geodata"


# Django 6.1's model checks query the database backend
@pytest.mark.django_db
def test_system_checks_are_clean() -> None:
    call_command("check", fail_level="WARNING")


@pytest.mark.django_db
def test_no_missing_migrations() -> None:
    call_command("makemigrations", "codenerix_geodata", "--check", "--dry-run", verbosity=0)


def test_every_module_is_found() -> None:
    # Guards the parametrization below against walking the wrong directory
    assert "codenerix_geodata.models" in _modules()
    assert "codenerix_geodata.management.commands.populate_geodata" in _modules()


@pytest.mark.parametrize("name", _modules())
def test_module_imports(name: str) -> None:
    importlib.import_module(name)


def test_catalogs_are_the_shipped_ones() -> None:
    found = sorted(p.parts[-3] for p in _catalogs())
    assert found == CATALOG_LANGUAGES
    for po in _catalogs():
        assert po.with_suffix(".mo").is_file(), po


@needs_gettext
@pytest.mark.parametrize("po", _catalogs(), ids=lambda p: p.parts[-3])
def test_catalog_compiles(po: Path, tmp_path: Path) -> None:
    subprocess.run(
        ["msgfmt", "--check", "-o", str(tmp_path / "django.mo"), str(po)],
        check=True,
    )


@needs_gettext
@pytest.mark.parametrize("po", _catalogs(), ids=lambda p: p.parts[-3])
def test_shipped_mo_matches_po(po: Path, tmp_path: Path) -> None:
    # A .po edited without recompiling would ship stale translations
    fresh = tmp_path / "django.mo"
    subprocess.run(["msgfmt", "-o", str(fresh), str(po)], check=True)
    assert _messages(po.with_suffix(".mo")) == _messages(fresh)


def test_data_files_are_the_shipped_ones() -> None:
    found = sorted(p.name for p in (PACKAGE_DIR / "data").iterdir())
    assert found == DATA_FILES


def test_command_data_files_exist() -> None:
    # The file names populate_geodata opens, for every language it supports
    names = {
        *populate_geodata.COUNTRY_DATA_FILES.values(),
        *populate_geodata.CITY_DATA_FILES.values(),
    }
    assert names == set(DATA_FILES)


@pytest.mark.parametrize("name", DATA_FILES)
def test_data_file_is_readable(name: str) -> None:
    # Full decompression: a truncated or corrupt archive fails here
    with bz2.open(PACKAGE_DIR / "data" / name, "rt", encoding="utf-8") as data:
        header = data.readline()
        rows = sum(1 for _ in data)
    assert header.startswith("geoname_id,locale_code,continent_code,continent_name,")
    assert rows > 0
