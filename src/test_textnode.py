import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    
    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a different text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_eq_with_url(self):
        node = TextNode("This is a text node", TextType.BOLD, "www.test.com")
        node2 = TextNode("This is a different text node", TextType.BOLD, "www.test.com")
        self.assertNotEqual(node, node2)
        
    def test_not_eq_with_url(self):
        node = TextNode("This is a text node", TextType.BOLD, "www.test.com")
        node2 = TextNode("This is a different text node", TextType.BOLD, "www.text.com")
        self.assertNotEqual(node, node2)
        
    def test_not_eq_type(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a different text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)
        
    def test_repr(self):
        node = TextNode("This is a text node", TextType.TEXT, "https://www.boot.dev")
        self.assertEqual(
            "TextNode(This is a text node, text, https://www.boot.dev)", repr(node)
        )
        
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
    
    # Additional tests for text_node_to_html_node method
    def test_text_node_to_html_node_text_type(self):
        """Test conversion of TEXT type to LeafNode."""
        node = TextNode("Plain text content", TextType.TEXT)
        html_node = node.text_node_to_html_node()
        
        self.assertIsNone(html_node.tag)
        self.assertEqual(html_node.value, "Plain text content")
        self.assertIsNone(html_node.props)
        self.assertIsNone(html_node.children)

    def test_text_node_to_html_node_bold_type(self):
        """Test conversion of BOLD type to LeafNode."""
        node = TextNode("Bold text", TextType.BOLD)
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")
        self.assertIsNone(html_node.props)
        self.assertIsNone(html_node.children)

    def test_text_node_to_html_node_italic_type(self):
        """Test conversion of ITALIC type to LeafNode."""
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")
        self.assertIsNone(html_node.props)
        self.assertIsNone(html_node.children)

    def test_text_node_to_html_node_code_type(self):
        """Test conversion of CODE type to LeafNode."""
        node = TextNode("print('hello')", TextType.CODE)
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('hello')")
        self.assertIsNone(html_node.props)
        self.assertIsNone(html_node.children)

    def test_text_node_to_html_node_link_type(self):
        """Test conversion of LINK type to LeafNode."""
        node = TextNode("Click here", TextType.LINK, "https://www.example.com")
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Click here")
        self.assertEqual(html_node.props, {"href": "https://www.example.com"})
        self.assertIsNone(html_node.children)

    def test_text_node_to_html_node_image_type(self):
        """Test conversion of IMAGE type to LeafNode."""
        node = TextNode("Alt text for image", TextType.IMAGE, "https://www.example.com/image.jpg")
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")  # Images should have empty string value
        self.assertEqual(html_node.props, {
            "href": "https://www.example.com/image.jpg",
            "alt": "Alt text for image"
        })
        self.assertIsNone(html_node.children)

    def test_text_node_to_html_node_link_without_url(self):
        """Test conversion of LINK type without URL."""
        node = TextNode("Link text", TextType.LINK)  # No URL provided
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Link text")
        self.assertEqual(html_node.props, {"href": None})

    def test_text_node_to_html_node_image_without_url(self):
        """Test conversion of IMAGE type without URL."""
        node = TextNode("Image alt text", TextType.IMAGE)  # No URL provided
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")  # Empty string for images
        self.assertEqual(html_node.props, {
            "href": None,
            "alt": "Image alt text"
        })

    def test_text_node_to_html_node_empty_text(self):
        """Test conversion with empty text content."""
        test_cases = [
            (TextType.TEXT, None, ""),
            (TextType.BOLD, "b", ""),
            (TextType.ITALIC, "i", ""),
            (TextType.CODE, "code", ""),
            (TextType.LINK, "a", ""),
        ]
        
        for text_type, expected_tag, expected_value in test_cases:
            with self.subTest(text_type=text_type):
                node = TextNode("", text_type)
                html_node = node.text_node_to_html_node()
                
                self.assertEqual(html_node.tag, expected_tag)
                self.assertEqual(html_node.value, expected_value)

    def test_text_node_to_html_node_empty_text_image(self):
        """Test conversion with empty text for IMAGE type."""
        node = TextNode("", TextType.IMAGE, "https://example.com/img.jpg")
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")  # Always empty string for images
        self.assertEqual(html_node.props, {
            "href": "https://example.com/img.jpg",
            "alt": ""  # Empty alt text
        })

    def test_text_node_to_html_node_special_characters(self):
        """Test conversion with special characters in text."""
        special_text = "Text with & < > \" ' characters"
        
        test_cases = [
            (TextType.TEXT, None),
            (TextType.BOLD, "b"),
            (TextType.ITALIC, "i"),
            (TextType.CODE, "code"),
            (TextType.LINK, "a"),
        ]
        
        for text_type, expected_tag in test_cases:
            with self.subTest(text_type=text_type):
                node = TextNode(special_text, text_type)
                html_node = node.text_node_to_html_node()
                
                self.assertEqual(html_node.tag, expected_tag)
                self.assertEqual(html_node.value, special_text)

    def test_text_node_to_html_node_special_characters_image(self):
        """Test conversion with special characters for IMAGE type."""
        special_text = "Alt with & < > \" ' characters"
        node = TextNode(special_text, TextType.IMAGE, "https://example.com/img.jpg")
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props["alt"], special_text)

    def test_text_node_to_html_node_long_text(self):
        """Test conversion with long text content."""
        long_text = "This is a very long text " * 50
        
        node = TextNode(long_text, TextType.TEXT)
        html_node = node.text_node_to_html_node()
        
        self.assertIsNone(html_node.tag)
        self.assertEqual(html_node.value, long_text)

    def test_text_node_to_html_node_all_types_comprehensive(self):
        """Comprehensive test for all TextType conversions."""
        test_cases = [
            # (text, text_type, url, expected_tag, expected_value, expected_props)
            ("Plain text", TextType.TEXT, None, None, "Plain text", None),
            ("Bold text", TextType.BOLD, None, "b", "Bold text", None),
            ("Italic text", TextType.ITALIC, None, "i", "Italic text", None),
            ("Code snippet", TextType.CODE, None, "code", "Code snippet", None),
            ("Link text", TextType.LINK, "https://example.com", "a", "Link text", {"href": "https://example.com"}),
            ("Image alt", TextType.IMAGE, "https://example.com/img.jpg", "img", "", {"href": "https://example.com/img.jpg", "alt": "Image alt"}),
        ]
        
        for text, text_type, url, expected_tag, expected_value, expected_props in test_cases:
            with self.subTest(text_type=text_type):
                node = TextNode(text, text_type, url)
                html_node = node.text_node_to_html_node()
                
                self.assertEqual(html_node.tag, expected_tag)
                self.assertEqual(html_node.value, expected_value)
                self.assertEqual(html_node.props, expected_props)
                self.assertIsNone(html_node.children)

    def test_text_node_to_html_node_returns_leafnode_instance(self):
        """Test that text_node_to_html_node returns a LeafNode instance."""
        from htmlnode import LeafNode
        
        for text_type in TextType:
            with self.subTest(text_type=text_type):
                node = TextNode("test", text_type, "https://example.com")
                html_node = node.text_node_to_html_node()
                
                self.assertIsInstance(html_node, LeafNode)

    def test_text_node_to_html_node_integration_with_to_html(self):
        """Test that converted nodes can generate HTML correctly."""
        test_cases = [
            (TextNode("Plain text", TextType.TEXT), "Plain text"),
            (TextNode("Bold", TextType.BOLD), "<b>Bold</b>"),
            (TextNode("Italic", TextType.ITALIC), "<i>Italic</i>"),
            (TextNode("Code", TextType.CODE), "<code>Code</code>"),
            (TextNode("Link", TextType.LINK, "https://example.com"), '<a href="https://example.com">Link</a>'),
        ]
        
        for text_node, expected_html in test_cases:
            with self.subTest(text_type=text_node.text_type):
                html_node = text_node.text_node_to_html_node()
                result = html_node.to_html()
                self.assertEqual(result, expected_html)

    def test_text_node_to_html_node_image_integration(self):
        """Test IMAGE type integration with to_html method."""
        node = TextNode("Alt text", TextType.IMAGE, "https://example.com/image.jpg")
        html_node = node.text_node_to_html_node()
        result = html_node.to_html()
        
        # Should contain both href and alt attributes
        self.assertIn('href="https://example.com/image.jpg"', result)
        self.assertIn('alt="Alt text"', result)
        self.assertTrue(result.startswith('<img'))
        # Should be self-closing since value is empty string
        self.assertEqual(result, '<img src="https://example.com/image.jpg" alt="Alt text"></img>')

    def test_text_node_to_html_node_url_variations(self):
        """Test different URL formats for LINK and IMAGE types."""
        url_test_cases = [
            "https://www.example.com",
            "http://example.com",
            "https://example.com/path/to/resource",
            "https://example.com/path?query=value",
            "https://example.com/path#anchor",
            "/relative/path",
            "mailto:test@example.com",
            "../relative/path",
            "file:///local/path",
        ]
        
        for url in url_test_cases:
            with self.subTest(url=url):
                # Test LINK type
                link_node = TextNode("Link text", TextType.LINK, url)
                link_html = link_node.text_node_to_html_node()
                self.assertEqual(link_html.props["href"], url)
                
                # Test IMAGE type
                image_node = TextNode("Alt text", TextType.IMAGE, url)
                image_html = image_node.text_node_to_html_node()
                self.assertEqual(image_html.props["href"], url)

    def test_text_node_to_html_node_link_with_empty_url(self):
        """Test LINK type with empty string URL."""
        node = TextNode("Link text", TextType.LINK, "")
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Link text")
        self.assertEqual(html_node.props, {"href": ""})

    def test_text_node_to_html_node_image_with_empty_url(self):
        """Test IMAGE type with empty string URL."""
        node = TextNode("Alt text", TextType.IMAGE, "")
        html_node = node.text_node_to_html_node()
        
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"href": "", "alt": "Alt text"})

    def test_text_node_to_html_node_whitespace_text(self):
        """Test conversion with whitespace-only text."""
        whitespace_cases = [
            " ",
            "  ",
            "\t",
            "\n",
            "\r\n",
            "   \t\n   ",
        ]
        
        for whitespace in whitespace_cases:
            with self.subTest(whitespace=repr(whitespace)):
                # Test with TEXT type
                node = TextNode(whitespace, TextType.TEXT)
                html_node = node.text_node_to_html_node()
                self.assertEqual(html_node.value, whitespace)
                
                # Test with BOLD type
                node = TextNode(whitespace, TextType.BOLD)
                html_node = node.text_node_to_html_node()
                self.assertEqual(html_node.value, whitespace)

    def test_text_node_to_html_node_numeric_text(self):
        """Test conversion with numeric text content."""
        numeric_cases = ["123", "0", "-456", "3.14159", "1e10"]
        
        for numeric_text in numeric_cases:
            with self.subTest(numeric_text=numeric_text):
                node = TextNode(numeric_text, TextType.CODE)
                html_node = node.text_node_to_html_node()
                
                self.assertEqual(html_node.tag, "code")
                self.assertEqual(html_node.value, numeric_text)

    def test_text_node_to_html_node_unicode_text(self):
        """Test conversion with Unicode characters."""
        unicode_cases = [
            "Hello 世界",
            "Café ☕",
            "🚀 Rocket",
            "Ñoño niño",
            "Здравствуй мир",
        ]
        
        for unicode_text in unicode_cases:
            with self.subTest(unicode_text=unicode_text):
                node = TextNode(unicode_text, TextType.TEXT)
                html_node = node.text_node_to_html_node()
                
                self.assertEqual(html_node.value, unicode_text)

if __name__ == "__main__":
    unittest.main()