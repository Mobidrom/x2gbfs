from x2gbfs.providers.fleetster import FleetsterProvider
from x2gbfs.providers.mikar import MikarProvider

STATION = {
    '_id': 'station-1',
    'name': 'Station 1',
    'deleted': False,
    'extended': {
        'PublicCarsharing': {'hasPublicCarsharing': True},
        'GeoPosition': {'latitude': 51.1234567, 'longitude': 6.7654321},
    },
}

VEHICLE = {
    '_id': 'vehicle-1',
    'active': True,
    'deleted': False,
    'typeOfUsage': 'carsharing',
    'locationId': 'station-1',
    'brand': 'Renault',
    'model': 'Zoe',
    'engine': 'electric',
    'category': 'city',
    'transmission': 'automatic',
    'extended': {'Properties': {'doors': 5, 'aircondition': True, 'navigation': True}},
}


class MockFleetsterAPI:
    def all_stations(self):
        yield STATION

    def all_vehicles(self):
        yield VEHICLE

    def all_bookings_ending_after(self, utctimestamp):
        return []


CONFIG = {'feed_data': {'system_information': {'system_id': 'test'}}}


def test_mikar_vehicle_types_have_no_vehicle_accessories():
    _, _, vehicle_types_map, _ = MikarProvider(CONFIG, MockFleetsterAPI()).load_stations_and_vehicles(0)

    assert 'vehicle_accessories' not in vehicle_types_map['renault_zoe']


def test_other_fleetster_feeds_keep_vehicle_accessories():
    _, _, vehicle_types_map, _ = FleetsterProvider(CONFIG, MockFleetsterAPI()).load_stations_and_vehicles(0)

    assert vehicle_types_map['renault_zoe']['vehicle_accessories'] == [
        'doors_5',
        'air_conditioning',
        'navigation',
        'automatic',
    ]
