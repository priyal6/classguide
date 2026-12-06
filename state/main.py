# from without_pattern import TransportService, TransportMode

# transport_service = TransportService(TransportMode.WALKING)
# transport_service.eta()
# transport_service.directions()

# transport_service.set_mode(TransportMode.TRAIN)
# transport_service.eta()
# transport_service.directions()

from transport_Service import TransportService
from bike_mode import BikeMode

b = BikeMode()
transport_service=TransportService(b)
transport_service.eta()
transport_service.directions()