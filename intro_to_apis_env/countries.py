import requests

class CountryExplorer:
    def __init__(self):
        self.base_url = "https://restcountries.com/v3.1"

    def get_country_by_name(self, country_name):
        """Get detailed info about a country, given the country name"""
        url = f"{self.base_url}/name/{country_name}"

        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status() # Raise error depending on status?

            # REST Countries returns a list, we want the first match
            countries = response.json()
            country = countries[0]

            #print(country) # Shows what you can extract

            return {
                "name": country["name"]["common"],
                "official_name": country["name"]["official"],
                "capital": country.get("capital", ["N/A"])[0],
                "population": country["population"],
                "region": country["region"],
                "languages": list(country.get("languages", {}).values()),
                "currencies": [curr["name"] for curr in country.get("currencies", {}).values()],
                "flag": country.get("flag", "🏳️")
            }

        except requests.RequestException as e:
            print(f"Error fetching country data {e}")
            return None
        except (KeyError, IndexError) as e:
            print(f"Error parsing country data: {e}")

    def display_country(self, country_data):
        """Display country info in a nice format"""
        if not country_data:
            print("No country data to retrieve")
            return
        
        print(f"\n🌍 {country_data['name']} {country_data['flag']}")
        print(f"Official Name: {country_data['official_name']}")
        print(f"Capital: {country_data['capital']}")
        print(f"Population: {country_data['population']:,}")
        print(f"Region: {country_data['region']}")
        print(f"Languages: {', '.join(country_data['languages'])}")
        print(f"Currencies: {', '.join(country_data['currencies'])}")

# Test the country explorer
explorer = CountryExplorer()
country = explorer.get_country_by_name("Japan")
explorer.display_country(country)