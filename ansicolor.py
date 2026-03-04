def ansicolor(b, c, text):
    """
    Format text with the given 8-bit ANSI color code.
    
    Args:
        color_code (int): 8-bit ANSI color code (0-255)
        text (str): Text to format
        bg_color_code (int, optional): 8-bit ANSI background color code (0-255)
        
    Returns:
        str: Formatted text with ANSI color codes
    """
    if not 0 <= c <= 255:
        raise ValueError("Color code must be between 0 and 255")
    if not 0 <= b <= 255:
        raise ValueError("Background color code must be between 0 and 255")
    return f"\033[38;5;{c};48;5;{b}m{text}\033[0m"


