#you should execute in the google collab in vs code it can't be exxcute this code.........

from geopy.geocoders import Nominatim
geolocator = Nominatim(user_agent="geoapi")
location = geolocator.reverse("13.657170,76.603611")
print("Approximate address:", location.address)