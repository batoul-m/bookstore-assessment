from functools import wraps

def audit_log(func):
    @wraps(func)
    def wrapper(*arg, **kwargs):
        print(f"\n[LOG] Calling: {func.__name__}")
        try:
            result = func(*arg, **kwargs)
            print(f"\n[LOG] {func.__name__} completed successfully.")
            return result
        except Exception as e:
            print(f"[ERROR] {func.__name__} failed: {e}")
            raise
    return wrapper