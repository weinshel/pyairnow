'''Retrieve a list of Current Observations'''
from typing import Callable, Coroutine, Optional, Union

# Unified current-observations endpoint (by zip code or latitude/longitude).
# Replaces the retired aq/observation/{zipCode,latLong}/current endpoints. The
# lookup boundary is now agency-controlled, so a distance parameter is no
# longer accepted.
OBSERVATION_ENDPOINT = 'aq/observation/current/ziplatLong'


class Observations:
    '''
    Class to retrieve the current air quality observations by zip code or by
    latitude and longitude.
    '''
    def __init__(self, request: Callable[..., Coroutine]) -> None:
        self._request = request

    async def zipCode(
        self,
        zipCode: str,
    ) -> list:
        '''Request current observation for zip code'''
        params: dict = dict(zipCode=zipCode)

        return await self._request(
            OBSERVATION_ENDPOINT,
            params=params
        )

    async def latLong(
        self,
        latitude: Optional[Union[float, str]] = None,
        longitude: Optional[Union[float, str]] = None,
    ) -> list:
        '''Request current observation for latitude/longitude'''
        params: dict = dict(
            latitude=str(latitude),
            longitude=str(longitude),
        )

        return await self._request(
            OBSERVATION_ENDPOINT,
            params=params
        )
