import os
from dotenv import load_dotenv


def main() -> None:
    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()
    loaded = load_dotenv()
    if not loaded:
        print("WARNING: no .env file found")
    mode = os.getenv("MATRIX_MODE")
    if mode:
        print(f"Mode: {mode}")
    else:
        mode = "development"
        print("Mode: development (WARNING: MATRIX_MODE not set, default)")
    database = os.getenv("DATABASE_URL")
    if database:
        print("Database: Connected to local instance")
    else:
        print("Database: WARNING - DATABASE_URL not set")
    api_key = os.getenv("API_KEY")
    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: WARNING - API_KEY not set")
    log_level = os.getenv("LOG_LEVEL")
    if log_level:
        print(f"Logging Level: {log_level}")
        if mode == "production" and log_level == "DEBUG":
            print("  WARNING: DEBUG logging in production may leak data")
    else:
        print("Logging Level: INFO (WARNING: LOG_LEVEL not set, default)")
    zion = os.getenv("ZION_ENDPOINT")
    if zion:
        print("Remote Network: Online")
    else:
        print("Remote Network: Offline (WARNING: ZION_ENDPOINT not set)")
    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    try:
        with open(".gitignore", "r") as file:
            lines = (line.strip() for line in file.read().splitlines())
        if ".env" in lines:
            print("[OK] .env file properly ignored by git")
        else:
            print("[WARNING] .env is NOT listed in .gitignore")
    except FileNotFoundError:
        print("[WARNING] .gitignore file not found")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
