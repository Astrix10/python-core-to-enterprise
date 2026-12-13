"""Intermediate: generate an unpredictable URL-safe token."""
import secrets

if __name__ == "__main__":
    print(secrets.token_urlsafe(24))
