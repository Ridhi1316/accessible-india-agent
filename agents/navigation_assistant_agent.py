from tools import geocode_address, find_nearby_hospitals


class NavigationAssistantAgent:
    def __init__(self, memory_bank):
        self.memory = memory_bank


    def find_routes(self, user_id: str, text: str):
        loc = geocode_address(text)
        hospitals = find_nearby_hospitals(loc['lat'], loc['lon'])
        return {'location': loc, 'hospitals': hospitals}


