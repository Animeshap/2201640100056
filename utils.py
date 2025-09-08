import secrets
import string
import re


ALPHABET = string.ascii_letters + string.digits


def generate_shortcode(length: int = 6) -> str:
return ''.join(secrets.choice(ALPHABET) for _ in range(length))


CUSTOM_SHORTCODE_RE = re.compile(r"^[A-Za-z0-9_-]{4,64}$")


def is_valid_custom_shortcode(sc: str) -> bool:
return CUSTOM_SHORTCODE_RE.match(sc) is not None