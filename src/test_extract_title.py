import unittest
from extract_title import extract_title

class TestExtractTitle(unittest.TestCase):
    """Test cases for extract_title function."""

    def test_extract_title_simple(self):
        """Test extracting simple title."""
        markdown = "# Hello"
        result = extract_title(markdown)
        self.assertEqual(result, "Hello")

    def test_extract_title_with_extra_spaces(self):
        """Test extracting title with extra spaces."""
        markdown = "#   Hello World   "
        result = extract_title(markdown)
        self.assertEqual(result, "Hello World")

    def test_extract_title_multiline(self):
        """Test extracting title from multiline markdown."""
        markdown = """Some text before

# My Great Title

Some content after the title."""
        result = extract_title(markdown)
        self.assertEqual(result, "My Great Title")

    def test_extract_title_with_formatting(self):
        """Test extracting title with inline formatting."""
        markdown = "# My **Bold** Title"
        result = extract_title(markdown)
        self.assertEqual(result, "My **Bold** Title")

    def test_extract_title_first_h1_only(self):
        """Test that only the first h1 is extracted."""
        markdown = """# First Title

Some content

# Second Title"""
        result = extract_title(markdown)
        self.assertEqual(result, "First Title")

    def test_extract_title_ignores_h2_and_below(self):
        """Test that h2, h3, etc. are ignored."""
        markdown = """## This is h2

### This is h3

# This is h1

#### This is h4"""
        result = extract_title(markdown)
        self.assertEqual(result, "This is h1")

    def test_extract_title_no_h1_raises_exception(self):
        """Test that missing h1 raises ValueError."""
        markdown = """## This is only h2

### This is h3

Some regular text."""
        
        with self.assertRaises(ValueError) as context:
            extract_title(markdown)
        
        self.assertEqual(str(context.exception), "No h1 header found in markdown")

    def test_extract_title_empty_string_raises_exception(self):
        """Test that empty string raises ValueError."""
        with self.assertRaises(ValueError):
            extract_title("")

    def test_extract_title_none_raises_exception(self):
        """Test that None raises ValueError."""
        with self.assertRaises(ValueError):
            extract_title(None)

    def test_extract_title_no_space_after_hash(self):
        """Test that # without space is not considered h1."""
        markdown = """#NotATitle

## This is h2

Some text."""
        
        with self.assertRaises(ValueError):
            extract_title(markdown)

    def test_extract_title_empty_h1_raises_exception(self):
        """Test that empty h1 (just #) raises ValueError."""
        markdown = "# \n\nSome content"
        
        with self.assertRaises(ValueError):
            extract_title(markdown)

    def test_extract_title_hash_in_middle_of_line(self):
        """Test that # in middle of line is ignored."""
        markdown = """This line has # in the middle

# Real Title

More content"""
        result = extract_title(markdown)
        self.assertEqual(result, "Real Title")

    def test_extract_title_with_leading_whitespace(self):
        """Test title line with leading whitespace."""
        markdown = """   # Indented Title

Some content"""
        
        # Leading whitespace before # should not be valid h1
        with self.assertRaises(ValueError):
            extract_title(markdown)

    def test_extract_title_unicode_content(self):
        """Test extracting title with Unicode characters."""
        markdown = "# 你好世界 🌍"
        result = extract_title(markdown)
        self.assertEqual(result, "你好世界 🌍")


if __name__ == "__main__":
    unittest.main()