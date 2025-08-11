def get_image_format_from_extension(file_extension):
    """
    Get the image format from the file extension

    Args:
        file_extension: str - the file extension without the dot
    """
    # Dictionary mapping file extensions to image formats
    image_formats = {
        "jpg": "JPEG",
        "jpeg": "JPEG",
        "png": "PNG",
        "bmp": "BMP",
        "gif": "GIF",
        "tiff": "TIFF",
        "webp": "WEBP",
        "heif": "HEIF",
        # You can easily add more formats as required
    }

    # Convert the file extension to lowercase for uniformity
    return image_formats.get(file_extension.lower(), "Unknown format")
