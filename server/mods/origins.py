"""URL origin utilities."""
from urllib.parse import urlparse


def compute_local_origins(port=None):
    """Compute local origin URLs.

    Returns a list of 4 local origins for HTTP and HTTPS on localhost and 127.0.0.1.
    If port is provided, it will be appended to each origin.

    Args:
        port: Optional port number to include in origins.

    Returns:
        List of 4 origin strings.
    """
    hosts = ["127.0.0.1", "localhost"]
    schemes = ["http", "https"]
    origins = []

    for scheme in schemes:
        for host in hosts:
            if port is not None:
                origins.append(f"{scheme}://{host}:{port}")
            else:
                origins.append(f"{scheme}://{host}")

    return origins


def normalize_origins(urls):
    """Normalize URLs to origins.

    Extracts the origin (scheme + host + port) from each URL, stripping any paths.
    Deduplicates the results.

    Args:
        urls: List of URL strings.

    Returns:
        Set of normalized origin strings.

    Raises:
        AssertionError: If any URL is missing a scheme.
    """
    origins = set()

    for url in urls:
        parsed = urlparse(url)
        assert parsed.scheme, f"URL missing scheme: {url}"

        if parsed.port:
            origin = f"{parsed.scheme}://{parsed.hostname}:{parsed.port}"
        else:
            origin = f"{parsed.scheme}://{parsed.hostname}"

        origins.add(origin)

    return origins
