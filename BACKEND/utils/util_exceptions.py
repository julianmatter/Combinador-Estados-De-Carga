# Archivo: BACKEND\utils\util_exceptions.py

from functools import wraps
from colorama import Fore
import traceback

def safe_call(show_trace=False):
    """
    Decorador para envolver métodos de clase con control de errores.
    Imprime el nombre de la clase, método y mensaje de error capturado.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                cls = args[0].__class__.__name__
                method = func.__name__
                print(Fore.RED + f"[ERROR] {cls}.{method}(): {e}" + Fore.RESET)
                if show_trace:
                    traceback.print_exc()
        return wrapper
    return decorator