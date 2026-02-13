import sys
print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version}")
print("\nAttempting imports...")

try:
    import pandas as pd
    print(f"✓ pandas {pd.__version__} - SUCCESS")
except ImportError as e:
    print(f"✗ pandas - FAILED: {e}")

try:
    import matplotlib.pyplot as plt
    print(f"✓ matplotlib - SUCCESS")
except ImportError as e:
    print(f"✗ matplotlib - FAILED: {e}")

try:
    from sklearn.linear_model import LinearRegression
    print(f"✓ sklearn - SUCCESS")
except ImportError as e:
    print(f"✗ sklearn - FAILED: {e}")

print("\nAll imports completed!")
