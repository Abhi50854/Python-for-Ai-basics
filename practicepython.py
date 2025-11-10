# import requests

# def get_weather(latitude, longitude):
#     response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
#     data = response.json()
#     return data['current']['temperature_2m']

# # Get temperature for different cities
# paris_temp = get_weather(48.85, 2.35)
# london_temp = get_weather(51.50, -0.12)
# tokyo_temp = get_weather(35.68, 139.69)

# print(f"Paris: {paris_temp}°C")
# print(f"London: {london_temp}°C")
# print(f"Tokyo: {tokyo_temp}°C")


#new code below_----------------------------practical class for AI engineering:

class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"

# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key", max_tokens=50)

# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)        # gpt-3.5-turbo
print(prod_config.model)       # gpt-4
print(prod_config.max_tokens)  # 1000