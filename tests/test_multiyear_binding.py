"""Regression tests for optional filter binding without AQS credentials."""

from datetime import date
from unittest import TestCase
from unittest.mock import patch

from pyaqsapi import helperfunctions
from pyaqsapi.bystate import sampledata


class TestMultiyearBinding(TestCase):
    """Exercise real service methods with the API transport replaced."""

    def test_optional_filter_combinations(self) -> None:
        """Optional filters must retain their names across service types."""
        locations = {
            "site": {"stateFIPS": "01", "countycode": "003", "sitenum": "0012"},
            "county": {"stateFIPS": "01", "countycode": "003"},
            "state": {"stateFIPS": "01"},
            "box": {"minlat": "1", "maxlat": "2", "minlon": "3", "maxlon": "4"},
            "cbsa": {"cbsa_code": "101"},
            "pqao": {"pqao_code": "102"},
            "MA": {"MA_code": "103"},
        }
        location_names = {
            "stateFIPS": "state",
            "countycode": "county",
            "sitenum": "site",
            "cbsa_code": "cbsa",
            "pqao_code": "pqao",
            "MA_code": "agency",
        }
        available = {"duration": "1", "cbdate": date(2025, 4, 1), "cedate": date(2025, 5, 1)}
        for kind, location in locations.items():
            names = ("cbdate", "cedate") if kind in {"pqao", "MA"} else tuple(available)
            for mask in range(1 << len(names)):
                filters = {name: available[name] if mask & (1 << i) else None for i, name in enumerate(names)}
                for single in (False, True):
                    with self.subTest(kind=kind, mask=mask, single=single):
                        with patch.object(helperfunctions.AQSAPI_V2, "_AQSAPI_V2__aqs") as transport:
                            start, end = date(2024, 3, 1), date(2025, 6, 1)
                            service = "monitors" if single else "dailyData"
                            result = helperfunctions._aqsmultiyearcall(
                                "_aqs_services_by_" + kind,
                                "44201",
                                start,
                                end,
                                service,
                                singlecall=single,
                                **location,
                                **filters,
                            )
                            dates = [(start, end)] if single else [(start, date(2024, 12, 31)), (date(2025, 1, 1), end)]
                            self.assertEqual(len(result), len(dates))
                            self.assertEqual(transport.call_count, len(dates))
                            for sent, (begin, finish) in zip(transport.call_args_list, dates, strict=True):
                                args = sent.kwargs["variables"]
                                self.assertEqual((args["bdate"], args["edate"]), (begin, finish))
                                self.assertEqual(args["param"], "44201")
                                self.assertEqual(sent.kwargs["service"], service)
                                for name, expected in location.items():
                                    self.assertEqual(args[location_names.get(name, name)], expected)
                                for name, expected in filters.items():
                                    self.assertEqual(args[name], expected)

    def test_public_sampledata_ending_change_date(self) -> None:
        """The public wrapper must forward an isolated ending change date."""
        ending_change = date(2025, 5, 1)
        with patch.object(helperfunctions.AQSAPI_V2, "_AQSAPI_V2__aqs") as transport:
            sampledata(
                parameter="44201",
                bdate=date(2025, 1, 1),
                edate=date(2025, 6, 1),
                stateFIPS="01",
                cedate=ending_change,
                return_header=True,
            )
            transport.assert_called_once()
            args = transport.call_args.kwargs["variables"]
            self.assertIsNone(args["duration"])
            self.assertIsNone(args["cbdate"])
            self.assertEqual(args["cedate"], ending_change)
