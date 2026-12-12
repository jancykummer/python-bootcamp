# TODO: Add more country codes
country_codes = {
    "PH": "Philippines",
    "US": "United States",
    "CH": "Switzerland",
    "JP": "Japan",
}
# TODO: Print the country for the given country code
country_code = input("Enter country code: ")
print(country_codes[country_code])
# TODO: If the key is not found, print Unknown
country_code = input("Enter country code: ")

# TODO: Print all codes
for country_code in country_codes.keys():
    print(country_code)

# TODO: Print all countries
for country_code in country_codes.values():
    print(country_code)

