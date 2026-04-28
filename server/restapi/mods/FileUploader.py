"""FileUploader utilities."""
import os


def sanitize_filename(filename):
    """Sanitize a filename for safe file system usage.

    - Strips directory components (path traversal protection)
    - Truncates to 255 characters while preserving extension

    Args:
        filename: The filename to sanitize.

    Returns:
        A safe filename string.
    """
    # Get just the filename (strip directory components)
    name = os.path.basename(filename)

    # If already within limit, return as-is
    max_length = 255
    if len(name) <= max_length:
        return name

    # Need to truncate while preserving extension
    base, ext = os.path.splitext(name)

    # Calculate how much space we have for the base
    available = max_length - len(ext)

    # Truncate base and add extension back
    if available > 0:
        return base[:available] + ext
    else:
        # Extension is too long, just truncate the whole thing
        return name[:max_length]
