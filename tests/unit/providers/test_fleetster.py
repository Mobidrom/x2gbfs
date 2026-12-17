from x2gbfs.providers.fleetster import FleetsterProvider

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
}


class MockFleetsterAPI:
    def all_stations(self):
        yield STATION

    def all_vehicles(self):
        yield VEHICLE

    def all_bookings_ending_after(self, utctimestamp):
        return []


def test_station_based_vehicles_get_station_coordinates():
    config = {'feed_data': {'system_information': {'system_id': 'test'}}}
    provider = FleetsterProvider(config, MockFleetsterAPI())

    _, _, _, vehicles_map = provider.load_stations_and_vehicles(0)

    vehicle = vehicles_map['vehicle-1']
    assert vehicle['station_id'] == 'station-1'
    assert vehicle['lat'] == 51.1234567
    assert vehicle['lon'] == 6.7654321
