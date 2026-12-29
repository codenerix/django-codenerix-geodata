"""populate_geodata loads a slice of the shipped files into the models."""

import bz2
import csv
from pathlib import Path

import pytest
from django.core.management import call_command

from codenerix_geodata import models
from codenerix_geodata.management.commands import populate_geodata

DATA = Path(populate_geodata.__file__).parents[2] / "data"


def _slice(source: str, target: Path) -> str:
    # The rows of two countries: Andorra has regions, Spain provinces as well
    with bz2.open(DATA / source, "rt", encoding="utf-8", newline="") as data:
        header, *rows = csv.reader(data)
    left = {"AD": 10, "ES": 60}
    with bz2.open(target / source, "wt", encoding="utf-8", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(header)
        for row in rows:
            if left.get(row[4], 0) > 0:
                left[row[4]] -= 1
                writer.writerow(row)
    return str(target / source)


@pytest.mark.django_db
def test_populate_loads_every_model(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    for files in (populate_geodata.COUNTRY_DATA_FILES, populate_geodata.CITY_DATA_FILES):
        for language, name in list(files.items()):
            monkeypatch.setitem(files, language, _slice(name, tmp_path))
    call_command("populate_geodata")
    for name in ("Continent", "Country", "Region", "Province", "City"):
        total = getattr(models, name).objects.count()
        assert total > 0, name
        for language in ("EN", "ES"):
            assert getattr(models, f"{name}GeoName{language}").objects.count() == total, name
    assert models.CountryGeoNameEN.objects.get(country__code="ES").name == "Spain"
    assert models.CountryGeoNameES.objects.get(country__code="ES").name == "Espa\u00f1a"
