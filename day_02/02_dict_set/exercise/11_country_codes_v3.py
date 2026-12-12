# TODO: Add more country codes
from dis import UNKNOWN
country_codes = {
    "PH": "Philippines",
    "US": "United States",
    "CH": "Switzerland",
    "JP": "Japan",
}
# TODO: If the key is not found, print Unknown
country_code = input("Enter country code: ")
print(country_codes.get(country_code))

