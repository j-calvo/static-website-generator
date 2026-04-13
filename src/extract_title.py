import re

def extract_title(markdown):
    """
    Extract the h1 header from markdown text.
    
    Args:
        markdown (str): The markdown text to extract title from
        
    Returns:
        str: The title text without the # and whitespace
        
    Raises:
        ValueError: If no h1 header is found
    """
    if not markdown:
        raise ValueError("No h1 header found in markdown")
    
    lines = markdown.split('\n')
    
    for line in lines:
        # Check if line starts with exactly one # followed by space
        if re.match(r'^#\s+', line):
            # Extract everything after "# " and strip whitespace
            title = line[1:].strip()
            if title:
                return title
            else:
                raise ValueError("No h1 header found in markdown")
    
    raise ValueError("No h1 header found in markdown")