"""Tests for the behavior specified in SPECIFICATION.md."""

import pytest

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)


def test_parse_time_regular_time():
    assert parse_time("14:21") == 861


def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)


def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]


def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]

    assert average_temperature(measurements, "Köln") == 15.0


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)


def test_mitternacht():
    assert parse_time("00:00") == 0


def test_letzte_minute():
    assert parse_time("23:59") == 1439


def test_stunde_24():
    with pytest.raises(ValueError):
        parse_time("24:00")


def test_leerzeichen_um_stadt():
    messung = parse_measurement(" Köln ;12:00;20")
    assert messung == ("Köln", 720, 20.0)


def test_temperaturgrenzen():
    koeln = ("Köln", 600, 20.0)
    bonn = ("Bonn", 500, 10.0)
    messungen = [koeln, bonn]

    ergebnis = filter_by_temperature(messungen, 10, 20)

    assert ergebnis == [koeln, bonn]
    assert messungen == [koeln, bonn]


def test_durchschnitt_nur_fuer_koeln():
    messungen = [
        ("Köln", 600, 20.0),
        ("Bonn", 600, 10.0),
    ]
    assert average_temperature(messungen, "Köln") == 20.0


def test_leere_liste():
    with pytest.raises(ValueError):
        hottest_measurement([])
