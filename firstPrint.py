from dotenv import load_dotenv
import os
def main():
    loaded = load_dotenv(dotenv_path=".env")
    print(f"Loaded .env: {loaded}") 
    api_key = os.getenv("API_KEY")
    print(f"API KEY: {api_key}")
main()
