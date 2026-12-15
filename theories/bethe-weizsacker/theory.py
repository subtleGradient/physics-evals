"""The 1935 semi-empirical mass formula as a five-coefficient fit, and the constant-density radius law."""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
