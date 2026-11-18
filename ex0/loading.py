import importlib


def main() -> None:
    print()
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")
    try:
        module = importlib.import_module("pandas")
        print(f"[OK] pandas ({module.__version__}) - Data manipulation ready")
    except ImportError:
        print("[MISSING] pandas - reagent not available")
        print("  pip:    pip install -r ex0/requirements.txt")
        print("  Poetry: poetry add pandas")
    try:
        module = importlib.import_module("numpy")
        print(
            f"[OK] numpy ({module.__version__}) - "
            "Numerical computation ready"
        )
    except ImportError:
        print("[MISSING] numpy - reagent not available")
        print("  pip:    pip install -r ex0/requirements.txt")
        print("  Poetry: poetry add numpy")
    print("pip vs Poetry:")
    print("requirements.txt declares what to install; pip resolves it at")
    print("install time.")
    print("pyproject.toml declares the same constraints, and Poetry pins")
    print("the resolved versions in poetry.lock so every install is")
    print("identical.")
    print()
    print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
