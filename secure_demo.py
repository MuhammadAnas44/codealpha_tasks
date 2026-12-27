"""Safe, offline examples for the CodeAlpha secure-coding review task."""


def unsafe_query_example(username: str) -> str:
    """Illustrates a vulnerable query string. Never execute this query."""
    return "SELECT * FROM users WHERE username = '" + username + "'"


def safe_query_example(username: str):
    """Return query and parameters separately (DB-API placeholder style)."""
    query = "SELECT id, password_hash FROM users WHERE username = %s"
    parameters = (username,)
    return query, parameters


def generic_login_error() -> str:
    """Avoid revealing whether an account exists."""
    return "Invalid username or password."


if __name__ == "__main__":
    sample = "alice"
    print("Vulnerable query example (display only; do not execute):")
    print(unsafe_query_example(sample))
    query, params = safe_query_example(sample)
    print("\nSafer parameterized query:")
    print(query)
    print("Parameters:", params)
    print("\nGeneric login error:")
    print(generic_login_error())
    print("\nReminder: use a dedicated password-hashing library and rate limiting in a real app.")
