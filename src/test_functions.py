import unittest
from textnode import TextNode, TextType
from functions import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes, markdown_to_blocks


class TestSplitNodesDelimiter(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures for split_nodes_delimiter tests."""
        self.simple_text_node = TextNode("This is a simple text", TextType.TEXT)
        self.code_text_node = TextNode("This is `code` in text", TextType.TEXT)
        self.bold_text_node = TextNode("This is **bold** text", TextType.TEXT)
        self.italic_text_node = TextNode("This is _italic_ text", TextType.TEXT)

    def test_split_nodes_delimiter_code_single_occurrence(self):
        """Test splitting nodes with single code delimiter occurrence."""
        node = TextNode("This is `code` in text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0].text, "This is ")
        self.assertEqual(result[0].text_type, TextType.TEXT)
        self.assertEqual(result[1].text, "code")
        self.assertEqual(result[1].text_type, TextType.CODE)
        self.assertEqual(result[2].text, " in text")
        self.assertEqual(result[2].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_bold_single_occurrence(self):
        """Test splitting nodes with single bold delimiter occurrence."""
        node = TextNode("This is **bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0].text, "This is ")
        self.assertEqual(result[0].text_type, TextType.TEXT)
        self.assertEqual(result[1].text, "bold")
        self.assertEqual(result[1].text_type, TextType.BOLD)
        self.assertEqual(result[2].text, " text")
        self.assertEqual(result[2].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_italic_single_occurrence(self):
        """Test splitting nodes with single italic delimiter occurrence."""
        node = TextNode("This is _italic_ text", TextType.TEXT)
        result = split_nodes_delimiter([node], "_", TextType.ITALIC)
        
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0].text, "This is ")
        self.assertEqual(result[0].text_type, TextType.TEXT)
        self.assertEqual(result[1].text, "italic")
        self.assertEqual(result[1].text_type, TextType.ITALIC)
        self.assertEqual(result[2].text, " text")
        self.assertEqual(result[2].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_no_delimiter(self):
        """Test splitting nodes with no delimiter present."""
        node = TextNode("This is plain text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].text, "This is plain text")
        self.assertEqual(result[0].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_multiple_occurrences(self):
        """Test splitting nodes with multiple delimiter occurrences."""
        node = TextNode("This `code1` and `code2` text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        expected_data = [
            ("This ", TextType.TEXT),
            ("code1", TextType.CODE),
            (" and ", TextType.TEXT),
            ("code2", TextType.CODE),
            (" text", TextType.TEXT)
        ]
        
        self.assertEqual(len(result), 5)
        for i, (expected_text, expected_type) in enumerate(expected_data):
            self.assertEqual(result[i].text, expected_text)
            self.assertEqual(result[i].text_type, expected_type)

    def test_split_nodes_delimiter_uneven_delimiters(self):
        """Test that uneven delimiter count raises ValueError."""
        node = TextNode("This is `unclosed code text", TextType.TEXT)
        
        with self.assertRaises(ValueError) as context:
            split_nodes_delimiter([node], "`", TextType.CODE)
        
        self.assertEqual(str(context.exception), "invalid markdown, formatted section not closed")

    def test_split_nodes_delimiter_empty_text(self):
        """Test splitting nodes with empty text."""
        node = TextNode("", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        # Empty text results in empty list due to continue statement
        self.assertEqual(len(result), 0)

    def test_split_nodes_delimiter_only_delimiters(self):
        """Test splitting nodes with only delimiters."""
        node = TextNode("``", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        # Empty sections are skipped, so this should result in empty list
        self.assertEqual(len(result), 0)

    def test_split_nodes_delimiter_consecutive_delimiters(self):
        """Test splitting nodes with consecutive delimiters."""
        node = TextNode("Text `code1``code2` more text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        # Empty section between consecutive delimiters is skipped
        expected_data = [
            ("Text ", TextType.TEXT),
            ("code1", TextType.CODE),
            ("code2", TextType.CODE),
            (" more text", TextType.TEXT)
        ]
        
        self.assertEqual(len(result), 4)
        for i, (expected_text, expected_type) in enumerate(expected_data):
            self.assertEqual(result[i].text, expected_text)
            self.assertEqual(result[i].text_type, expected_type)

    def test_split_nodes_delimiter_non_text_node_type(self):
        """Test that non-TEXT type nodes are passed through unchanged."""
        bold_node = TextNode("This is already bold", TextType.BOLD)
        code_node = TextNode("This is already code", TextType.CODE)
        text_node = TextNode("This has `code` in it", TextType.TEXT)
        
        result = split_nodes_delimiter([bold_node, code_node, text_node], "`", TextType.CODE)
        
        # Should have: bold_node, code_node, then 3 split nodes from text_node
        self.assertEqual(len(result), 5)
        
        # First two should be unchanged
        self.assertEqual(result[0], bold_node)
        self.assertEqual(result[1], code_node)
        
        # Last three should be the split text_node
        self.assertEqual(result[2].text, "This has ")
        self.assertEqual(result[2].text_type, TextType.TEXT)
        self.assertEqual(result[3].text, "code")
        self.assertEqual(result[3].text_type, TextType.CODE)
        self.assertEqual(result[4].text, " in it")
        self.assertEqual(result[4].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_multiple_text_nodes(self):
        """Test splitting multiple TEXT nodes."""
        node1 = TextNode("First `code` text", TextType.TEXT)
        node2 = TextNode("Second `code` text", TextType.TEXT)
        
        result = split_nodes_delimiter([node1, node2], "`", TextType.CODE)
        
        # Should have 6 nodes total (3 from each original node)
        self.assertEqual(len(result), 6)
        
        # Check first node split
        self.assertEqual(result[0].text, "First ")
        self.assertEqual(result[0].text_type, TextType.TEXT)
        self.assertEqual(result[1].text, "code")
        self.assertEqual(result[1].text_type, TextType.CODE)
        self.assertEqual(result[2].text, " text")
        self.assertEqual(result[2].text_type, TextType.TEXT)
        
        # Check second node split
        self.assertEqual(result[3].text, "Second ")
        self.assertEqual(result[3].text_type, TextType.TEXT)
        self.assertEqual(result[4].text, "code")
        self.assertEqual(result[4].text_type, TextType.CODE)
        self.assertEqual(result[5].text, " text")
        self.assertEqual(result[5].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_edge_case_single_delimiter(self):
        """Test edge case with single delimiter (should raise ValueError)."""
        # Single delimiter at start
        node1 = TextNode("`code", TextType.TEXT)
        with self.assertRaises(ValueError) as context:
            split_nodes_delimiter([node1], "`", TextType.CODE)
        self.assertEqual(str(context.exception), "invalid markdown, formatted section not closed")
        
        # Single delimiter at end
        node2 = TextNode("text`", TextType.TEXT)
        with self.assertRaises(ValueError) as context:
            split_nodes_delimiter([node2], "`", TextType.CODE)
        self.assertEqual(str(context.exception), "invalid markdown, formatted section not closed")
        
        # Single delimiter in middle
        node3 = TextNode("some`text", TextType.TEXT)
        with self.assertRaises(ValueError) as context:
            split_nodes_delimiter([node3], "`", TextType.CODE)
        self.assertEqual(str(context.exception), "invalid markdown, formatted section not closed")

    def test_split_nodes_delimiter_special_characters(self):
        """Test splitting with special characters in text."""
        node = TextNode("Text with `special & < > chars` here", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        expected_data = [
            ("Text with ", TextType.TEXT),
            ("special & < > chars", TextType.CODE),
            (" here", TextType.TEXT)
        ]
        
        self.assertEqual(len(result), 3)
        for i, (expected_text, expected_type) in enumerate(expected_data):
            self.assertEqual(result[i].text, expected_text)
            self.assertEqual(result[i].text_type, expected_type)

    def test_split_nodes_delimiter_whitespace_handling(self):
        """Test splitting with various whitespace scenarios."""
        test_cases = [
            ("Text ` code ` text", [("Text ", TextType.TEXT), (" code ", TextType.CODE), (" text", TextType.TEXT)]),
            ("Text `\tcode\t` text", [("Text ", TextType.TEXT), ("\tcode\t", TextType.CODE), (" text", TextType.TEXT)]),
            ("Text `\ncode\n` text", [("Text ", TextType.TEXT), ("\ncode\n", TextType.CODE), (" text", TextType.TEXT)]),
        ]
        
        for test_text, expected_data in test_cases:
            with self.subTest(text=test_text):
                node = TextNode(test_text, TextType.TEXT)
                result = split_nodes_delimiter([node], "`", TextType.CODE)
                
                self.assertEqual(len(result), 3)
                for i, (expected_text, expected_type) in enumerate(expected_data):
                    self.assertEqual(result[i].text, expected_text)
                    self.assertEqual(result[i].text_type, expected_type)

    def test_split_nodes_delimiter_empty_delimiter_content(self):
        """Test splitting with empty content between delimiters."""
        node = TextNode("Text `` more text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        # Empty section is skipped, so only TEXT sections remain
        expected_data = [
            ("Text ", TextType.TEXT),
            (" more text", TextType.TEXT)
        ]
        
        self.assertEqual(len(result), 2)
        for i, (expected_text, expected_type) in enumerate(expected_data):
            self.assertEqual(result[i].text, expected_text)
            self.assertEqual(result[i].text_type, expected_type)

    def test_split_nodes_delimiter_at_boundaries(self):
        """Test splitting with delimiters at text boundaries."""
        # Delimiter at start
        node1 = TextNode("`code` text", TextType.TEXT)
        result1 = split_nodes_delimiter([node1], "`", TextType.CODE)
        
        # Empty first section is skipped
        expected1 = [
            ("code", TextType.CODE),
            (" text", TextType.TEXT)
        ]
        
        self.assertEqual(len(result1), 2)
        for i, (expected_text, expected_type) in enumerate(expected1):
            self.assertEqual(result1[i].text, expected_text)
            self.assertEqual(result1[i].text_type, expected_type)
        
        # Delimiter at end
        node2 = TextNode("text `code`", TextType.TEXT)
        result2 = split_nodes_delimiter([node2], "`", TextType.CODE)
        
        # Empty last section is skipped
        expected2 = [
            ("text ", TextType.TEXT),
            ("code", TextType.CODE)
        ]
        
        self.assertEqual(len(result2), 2)
        for i, (expected_text, expected_type) in enumerate(expected2):
            self.assertEqual(result2[i].text, expected_text)
            self.assertEqual(result2[i].text_type, expected_type)

    def test_split_nodes_delimiter_different_delimiters(self):
        """Test function with different delimiter types."""
        test_cases = [
            ("Text `code` here", "`", TextType.CODE),
            ("Text **bold** here", "**", TextType.BOLD),
            ("Text _italic_ here", "_", TextType.ITALIC),
            ("Text *asterisk* here", "*", TextType.ITALIC),
            ("Text ||spoiler|| here", "||", TextType.CODE),  # Custom delimiter
        ]
        
        for text, delimiter, text_type in test_cases:
            with self.subTest(delimiter=delimiter):
                node = TextNode(text, TextType.TEXT)
                result = split_nodes_delimiter([node], delimiter, text_type)
                
                self.assertEqual(len(result), 3)
                self.assertEqual(result[0].text_type, TextType.TEXT)
                self.assertEqual(result[1].text_type, text_type)
                self.assertEqual(result[2].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_mixed_node_types_in_list(self):
        """Test with mixed node types in input list."""
        nodes = [
            TextNode("Start text", TextType.TEXT),
            TextNode("Bold text", TextType.BOLD),
            TextNode("Text with `code` here", TextType.TEXT),
            TextNode("Italic text", TextType.ITALIC),
            TextNode("More `code` text", TextType.TEXT),
        ]
        
        result = split_nodes_delimiter(nodes, "`", TextType.CODE)
        
        # Should have: 1 + 1 + 3 + 1 + 3 = 9 nodes
        self.assertEqual(len(result), 9)
        
        # Check that non-TEXT nodes are preserved
        self.assertEqual(result[1].text, "Bold text")
        self.assertEqual(result[1].text_type, TextType.BOLD)
        self.assertEqual(result[5].text, "Italic text")
        self.assertEqual(result[5].text_type, TextType.ITALIC)

    def test_split_nodes_delimiter_empty_input_list(self):
        """Test with empty input list."""
        result = split_nodes_delimiter([], "`", TextType.CODE)
        self.assertEqual(result, [])

    def test_split_nodes_delimiter_long_text(self):
        """Test with long text content."""
        long_text = "This is a very long text " * 10
        node = TextNode(f"Start {long_text} `code` {long_text} end", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0].text, f"Start {long_text} ")
        self.assertEqual(result[0].text_type, TextType.TEXT)
        self.assertEqual(result[1].text, "code")
        self.assertEqual(result[1].text_type, TextType.CODE)
        self.assertEqual(result[2].text, f" {long_text} end")
        self.assertEqual(result[2].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_four_delimiters(self):
        """Test with four delimiters (two pairs)."""
        node = TextNode("Text `code1` middle `code2` end", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        expected_data = [
            ("Text ", TextType.TEXT),
            ("code1", TextType.CODE),
            (" middle ", TextType.TEXT),
            ("code2", TextType.CODE),
            (" end", TextType.TEXT)
        ]
        
        self.assertEqual(len(result), 5)
        for i, (expected_text, expected_type) in enumerate(expected_data):
            self.assertEqual(result[i].text, expected_text)
            self.assertEqual(result[i].text_type, expected_type)

    def test_split_nodes_delimiter_six_delimiters(self):
        """Test with six delimiters (three pairs)."""
        node = TextNode("`a` text `b` more `c`", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        # Empty sections at start and end are skipped
        expected_data = [
            ("a", TextType.CODE),
            (" text ", TextType.TEXT),
            ("b", TextType.CODE),
            (" more ", TextType.TEXT),
            ("c", TextType.CODE)
        ]
        
        self.assertEqual(len(result), 5)
        for i, (expected_text, expected_type) in enumerate(expected_data):
            self.assertEqual(result[i].text, expected_text)
            self.assertEqual(result[i].text_type, expected_type)

    def test_split_nodes_delimiter_unicode_content(self):
        """Test with Unicode characters."""
        node = TextNode("Hello `世界` world", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0].text, "Hello ")
        self.assertEqual(result[0].text_type, TextType.TEXT)
        self.assertEqual(result[1].text, "世界")
        self.assertEqual(result[1].text_type, TextType.CODE)
        self.assertEqual(result[2].text, " world")
        self.assertEqual(result[2].text_type, TextType.TEXT)

    def test_split_nodes_delimiter_three_delimiters_error(self):
        """Test that three delimiters raise ValueError."""
        node = TextNode("Text `code1` middle `unclosed", TextType.TEXT)
        
        with self.assertRaises(ValueError) as context:
            split_nodes_delimiter([node], "`", TextType.CODE)
        
        self.assertEqual(str(context.exception), "invalid markdown, formatted section not closed")

    def test_split_nodes_delimiter_five_delimiters_error(self):
        """Test that five delimiters raise ValueError."""
        node = TextNode("`a` text `b` more `unclosed", TextType.TEXT)
        
        with self.assertRaises(ValueError) as context:
            split_nodes_delimiter([node], "`", TextType.CODE)
        
        self.assertEqual(str(context.exception), "invalid markdown, formatted section not closed")

    def test_split_nodes_delimiter_empty_sections_only(self):
        """Test with only empty sections."""
        node = TextNode("````", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        # All sections are empty and get skipped
        self.assertEqual(len(result), 0)

    def test_split_nodes_delimiter_mixed_empty_and_content(self):
        """Test with mix of empty and content sections."""
        node = TextNode("`content1``content2`", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        
        # Empty sections are skipped
        expected_data = [
            ("content1", TextType.CODE),
            ("content2", TextType.CODE)
        ]
        
        self.assertEqual(len(result), 2)
        for i, (expected_text, expected_type) in enumerate(expected_data):
            self.assertEqual(result[i].text, expected_text)
            self.assertEqual(result[i].text_type, expected_type)
            
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)


class TestExtractMarkdownImages(unittest.TestCase):
    """Test cases for extract_markdown_images function."""

    def test_extract_markdown_images_single_image(self):
        """Test extracting a single markdown image."""
        text = "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        result = extract_markdown_images(text)
        expected = [("image", "https://i.imgur.com/zjjcJKZ.png")]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_multiple_images(self):
        """Test extracting multiple markdown images."""
        text = "Here's ![first image](https://example.com/img1.png) and ![second image](https://example.com/img2.jpg)"
        result = extract_markdown_images(text)
        expected = [
            ("first image", "https://example.com/img1.png"),
            ("second image", "https://example.com/img2.jpg")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_no_images(self):
        """Test text with no markdown images."""
        text = "This is just plain text with no images"
        result = extract_markdown_images(text)
        self.assertEqual(result, [])

    def test_extract_markdown_images_empty_text(self):
        """Test with empty text."""
        text = ""
        result = extract_markdown_images(text)
        self.assertEqual(result, [])

    def test_extract_markdown_images_empty_alt_text(self):
        """Test image with empty alt text."""
        text = "Image with empty alt: ![](https://example.com/image.png)"
        result = extract_markdown_images(text)
        expected = [("", "https://example.com/image.png")]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_empty_url(self):
        """Test image with empty URL."""
        text = "Image with empty URL: ![alt text]()"
        result = extract_markdown_images(text)
        expected = [("alt text", "")]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_both_empty(self):
        """Test image with both empty alt text and URL."""
        text = "Empty image: ![]()"
        result = extract_markdown_images(text)
        expected = [("", "")]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_special_characters_in_alt(self):
        """Test image with special characters in alt text."""
        text = "![Special chars: & < > \" '](https://example.com/image.png)"
        result = extract_markdown_images(text)
        expected = [("Special chars: & < > \" '", "https://example.com/image.png")]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_special_characters_in_url(self):
        """Test image with special characters in URL."""
        text = "![alt](https://example.com/path?query=value&other=123#anchor)"
        result = extract_markdown_images(text)
        expected = [("alt", "https://example.com/path?query=value&other=123#anchor")]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_relative_urls(self):
        """Test images with relative URLs."""
        text = "![local image](./images/local.png) and ![another](../assets/image.jpg)"
        result = extract_markdown_images(text)
        expected = [
            ("local image", "./images/local.png"),
            ("another", "../assets/image.jpg")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_mixed_with_links(self):
        """Test that images are extracted but links are ignored."""
        text = "![image](img.png) and [link](page.html) and ![another image](img2.png)"
        result = extract_markdown_images(text)
        expected = [
            ("image", "img.png"),
            ("another image", "img2.png")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_nested_brackets_in_alt(self):
        """Test that nested brackets in alt text are handled correctly."""
        # The regex should not match nested brackets
        text = "![alt [with] brackets](image.png)"
        result = extract_markdown_images(text)
        # Should not match due to nested brackets
        self.assertEqual(result, [])

    def test_extract_markdown_images_nested_parentheses_in_url(self):
        """Test that nested parentheses in URL are handled correctly."""
        # The regex should not match nested parentheses
        text = "![alt](url(with)parens.png)"
        result = extract_markdown_images(text)
        # Should not match due to nested parentheses
        self.assertEqual(result, [])

    def test_extract_markdown_images_whitespace_handling(self):
        """Test images with whitespace in alt text and URLs."""
        text = "![alt with spaces](https://example.com/image with spaces.png)"
        result = extract_markdown_images(text)
        expected = [("alt with spaces", "https://example.com/image with spaces.png")]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_unicode_content(self):
        """Test images with Unicode characters."""
        text = "![图片](https://example.com/图片.png) and ![🖼️](https://example.com/emoji.jpg)"
        result = extract_markdown_images(text)
        expected = [
            ("图片", "https://example.com/图片.png"),
            ("🖼️", "https://example.com/emoji.jpg")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_images_malformed_syntax(self):
        """Test with malformed markdown image syntax."""
        malformed_cases = [
            "![alt text(missing closing bracket",
            "!alt text](url.png)",  # Missing opening bracket
            "[alt text](url.png)",   # Missing exclamation mark
            "![alt text](url.png",   # Missing closing parenthesis
            "![alt text]url.png)",   # Missing opening parenthesis
        ]
        
        for text in malformed_cases:
            with self.subTest(text=text):
                result = extract_markdown_images(text)
                self.assertEqual(result, [])


class TestExtractMarkdownLinks(unittest.TestCase):
    """Test cases for extract_markdown_links function."""

    def test_extract_markdown_links_single_link(self):
        """Test extracting a single markdown link."""
        text = "This is text with a [link](https://www.example.com)"
        result = extract_markdown_links(text)
        expected = [("link", "https://www.example.com")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_multiple_links(self):
        """Test extracting multiple markdown links."""
        text = "Here's [first link](https://example.com) and [second link](https://google.com)"
        result = extract_markdown_links(text)
        expected = [
            ("first link", "https://example.com"),
            ("second link", "https://google.com")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_no_links(self):
        """Test text with no markdown links."""
        text = "This is just plain text with no links"
        result = extract_markdown_links(text)
        self.assertEqual(result, [])

    def test_extract_markdown_links_empty_text(self):
        """Test with empty text."""
        text = ""
        result = extract_markdown_links(text)
        self.assertEqual(result, [])

    def test_extract_markdown_links_empty_link_text(self):
        """Test link with empty link text."""
        text = "Link with empty text: [](https://example.com)"
        result = extract_markdown_links(text)
        expected = [("", "https://example.com")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_empty_url(self):
        """Test link with empty URL."""
        text = "Link with empty URL: [link text]()"
        result = extract_markdown_links(text)
        expected = [("link text", "")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_both_empty(self):
        """Test link with both empty text and URL."""
        text = "Empty link: []()"
        result = extract_markdown_links(text)
        expected = [("", "")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_ignores_images(self):
        """Test that images are ignored when extracting links."""
        text = "[link](page.html) and ![image](img.png) and [another link](page2.html)"
        result = extract_markdown_links(text)
        expected = [
            ("link", "page.html"),
            ("another link", "page2.html")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_special_characters_in_text(self):
        """Test link with special characters in link text."""
        text = "[Special chars: & < > \" '](https://example.com)"
        result = extract_markdown_links(text)
        expected = [("Special chars: & < > \" '", "https://example.com")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_special_characters_in_url(self):
        """Test link with special characters in URL."""
        text = "[link](https://example.com/path?query=value&other=123#anchor)"
        result = extract_markdown_links(text)
        expected = [("link", "https://example.com/path?query=value&other=123#anchor")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_relative_urls(self):
        """Test links with relative URLs."""
        text = "[local page](./pages/local.html) and [another](../assets/page.html)"
        result = extract_markdown_links(text)
        expected = [
            ("local page", "./pages/local.html"),
            ("another", "../assets/page.html")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_different_protocols(self):
        """Test links with different URL protocols."""
        text = "[HTTP](http://example.com) [HTTPS](https://example.com) [FTP](ftp://files.com) [mailto](mailto:test@example.com)"
        result = extract_markdown_links(text)
        expected = [
            ("HTTP", "http://example.com"),
            ("HTTPS", "https://example.com"),
            ("FTP", "ftp://files.com"),
            ("mailto", "mailto:test@example.com")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_nested_brackets_in_text(self):
        """Test that nested brackets in link text are handled correctly."""
        # The regex should not match nested brackets
        text = "[link [with] brackets](page.html)"
        result = extract_markdown_links(text)
        # Should not match due to nested brackets
        self.assertEqual(result, [])

    def test_extract_markdown_links_nested_parentheses_in_url(self):
        """Test that nested parentheses in URL are handled correctly."""
        # The regex should not match nested parentheses
        text = "[link](url(with)parens.html)"
        result = extract_markdown_links(text)
        # Should not match due to nested parentheses
        self.assertEqual(result, [])

    def test_extract_markdown_links_whitespace_handling(self):
        """Test links with whitespace in text and URLs."""
        text = "[link with spaces](https://example.com/page with spaces.html)"
        result = extract_markdown_links(text)
        expected = [("link with spaces", "https://example.com/page with spaces.html")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_unicode_content(self):
        """Test links with Unicode characters."""
        text = "[链接](https://example.com/页面.html) and [🔗](https://example.com/emoji.html)"
        result = extract_markdown_links(text)
        expected = [
            ("链接", "https://example.com/页面.html"),
            ("🔗", "https://example.com/emoji.html")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_malformed_syntax(self):
        """Test with malformed markdown link syntax."""
        malformed_cases = [
            "[link text(missing closing bracket",
            "link text](url.html)",    # Missing opening bracket
            "![link text](url.html)",  # Has exclamation mark (should be image)
            "[link text](url.html",    # Missing closing parenthesis
            "[link text]url.html)",    # Missing opening parenthesis
        ]
        
        for text in malformed_cases:
            with self.subTest(text=text):
                result = extract_markdown_links(text)
                self.assertEqual(result, [])

    def test_extract_markdown_links_mixed_with_images(self):
        """Test complex text with both links and images."""
        text = "Check out this [website](https://example.com) and this ![image](img.png) and [another link](page.html)"
        result = extract_markdown_links(text)
        expected = [
            ("website", "https://example.com"),
            ("another link", "page.html")
        ]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_adjacent_to_images(self):
        """Test links that are adjacent to images."""
        text = "![image](img.png)[link](page.html)"
        result = extract_markdown_links(text)
        expected = [("link", "page.html")]
        self.assertEqual(result, expected)

    def test_extract_markdown_links_case_sensitivity(self):
        """Test that link extraction is case sensitive for text but not syntax."""
        text = "[Link](URL.HTML) and [LINK](url.html)"
        result = extract_markdown_links(text)
        expected = [
            ("Link", "URL.HTML"),
            ("LINK", "url.html")
        ]
        self.assertEqual(result, expected)


class TestExtractMarkdownCombined(unittest.TestCase):
    """Test cases for both extract functions working together."""

    def test_extract_both_images_and_links(self):
        """Test extracting both images and links from the same text."""
        text = "Here's a [link](https://example.com) and an ![image](img.png)"
        
        images = extract_markdown_images(text)
        links = extract_markdown_links(text)
        
        expected_images = [("image", "img.png")]
        expected_links = [("link", "https://example.com")]
        
        self.assertEqual(images, expected_images)
        self.assertEqual(links, expected_links)

    def test_extract_complex_mixed_content(self):
        """Test with complex mixed content."""
        text = """
        Welcome to my [homepage](https://mysite.com)! 
        Here's my profile ![photo](profile.jpg) and 
        check out my [blog](blog.html) for more content.
        Also see this diagram: ![diagram](./assets/diagram.png)
        """
        
        images = extract_markdown_images(text)
        links = extract_markdown_links(text)
        
        expected_images = [
            ("photo", "profile.jpg"),
            ("diagram", "./assets/diagram.png")
        ]
        expected_links = [
            ("homepage", "https://mysite.com"),
            ("blog", "blog.html")
        ]
        
        self.assertEqual(images, expected_images)
        self.assertEqual(links, expected_links)

    def test_extract_no_matches_in_either(self):
        """Test text that has neither images nor links."""
        text = "This is just plain text with no markdown formatting."
        
        images = extract_markdown_images(text)
        links = extract_markdown_links(text)
        
        self.assertEqual(images, [])
        self.assertEqual(links, [])

class TestSplitNodesImage(unittest.TestCase):
    """Test cases for split_nodes_image function."""

    def test_split_nodes_image_single_image(self):
        """Test splitting nodes with single image."""
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        result = split_nodes_image([node])
        expected = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_multiple_images(self):
        """Test splitting nodes with multiple images."""
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        result = split_nodes_image([node])
        expected = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_no_images(self):
        """Test splitting nodes with no images."""
        node = TextNode("This is text with no images", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [node]
        self.assertEqual(result, expected)

    def test_split_nodes_image_empty_text(self):
        """Test splitting nodes with empty text."""
        node = TextNode("", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [node]
        self.assertEqual(result, expected)

    def test_split_nodes_image_only_image(self):
        """Test splitting nodes with only an image."""
        node = TextNode("![only image](https://example.com/img.png)", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("only image", TextType.IMAGE, "https://example.com/img.png")
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_image_at_start(self):
        """Test splitting nodes with image at the start."""
        node = TextNode("![start image](img.png) followed by text", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("start image", TextType.IMAGE, "img.png"),
            TextNode(" followed by text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_image_at_end(self):
        """Test splitting nodes with image at the end."""
        node = TextNode("Text followed by ![end image](img.png)", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("Text followed by ", TextType.TEXT),
            TextNode("end image", TextType.IMAGE, "img.png"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_empty_alt_text(self):
        """Test splitting nodes with empty alt text."""
        node = TextNode("Text with ![](image.png) empty alt", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("", TextType.IMAGE, "image.png"),
            TextNode(" empty alt", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_empty_url(self):
        """Test splitting nodes with empty URL."""
        node = TextNode("Text with ![alt text]() empty url", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("alt text", TextType.IMAGE, ""),
            TextNode(" empty url", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_non_text_nodes(self):
        """Test that non-TEXT nodes are passed through unchanged."""
        nodes = [
            TextNode("Bold text", TextType.BOLD),
            TextNode("Text with ![image](img.png)", TextType.TEXT),
            TextNode("Code text", TextType.CODE),
        ]
        result = split_nodes_image(nodes)
        expected = [
            TextNode("Bold text", TextType.BOLD),
            TextNode("Text with ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "img.png"),
            TextNode("Code text", TextType.CODE),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_multiple_nodes(self):
        """Test splitting multiple nodes with images."""
        nodes = [
            TextNode("First ![img1](url1.png) node", TextType.TEXT),
            TextNode("Second ![img2](url2.png) node", TextType.TEXT),
        ]
        result = split_nodes_image(nodes)
        expected = [
            TextNode("First ", TextType.TEXT),
            TextNode("img1", TextType.IMAGE, "url1.png"),
            TextNode(" node", TextType.TEXT),
            TextNode("Second ", TextType.TEXT),
            TextNode("img2", TextType.IMAGE, "url2.png"),
            TextNode(" node", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_consecutive_images(self):
        """Test splitting nodes with consecutive images."""
        node = TextNode("![first](img1.png)![second](img2.png)", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("first", TextType.IMAGE, "img1.png"),
            TextNode("second", TextType.IMAGE, "img2.png"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_special_characters(self):
        """Test splitting nodes with special characters in alt text and URLs."""
        node = TextNode("![alt & < >](https://example.com/img?q=1&p=2)", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("alt & < >", TextType.IMAGE, "https://example.com/img?q=1&p=2")
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_unicode_content(self):
        """Test splitting nodes with Unicode characters."""
        node = TextNode("Text ![图片](https://example.com/图片.png) more", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("Text ", TextType.TEXT),
            TextNode("图片", TextType.IMAGE, "https://example.com/图片.png"),
            TextNode(" more", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_mixed_with_links(self):
        """Test that images are split but links are left as text."""
        node = TextNode("![image](img.png) and [link](page.html)", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("image", TextType.IMAGE, "img.png"),
            TextNode(" and [link](page.html)", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_image_empty_input_list(self):
        """Test with empty input list."""
        result = split_nodes_image([])
        self.assertEqual(result, [])


class TestSplitNodesLink(unittest.TestCase):
    """Test cases for split_nodes_link function."""

    def test_split_nodes_link_single_link(self):
        """Test splitting nodes with single link."""
        node = TextNode(
            "This is text with a [link](https://www.example.com)",
            TextType.TEXT,
        )
        result = split_nodes_link([node])
        expected = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://www.example.com"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_multiple_links(self):
        """Test splitting nodes with multiple links."""
        node = TextNode(
            "This is text with a [link](https://example.com) and another [second link](https://google.com)",
            TextType.TEXT,
        )
        result = split_nodes_link([node])
        expected = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://example.com"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second link", TextType.LINK, "https://google.com"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_no_links(self):
        """Test splitting nodes with no links."""
        node = TextNode("This is text with no links", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [node]
        self.assertEqual(result, expected)

    def test_split_nodes_link_empty_text(self):
        """Test splitting nodes with empty text."""
        node = TextNode("", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [node]
        self.assertEqual(result, expected)

    def test_split_nodes_link_only_link(self):
        """Test splitting nodes with only a link."""
        node = TextNode("[only link](https://example.com)", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("only link", TextType.LINK, "https://example.com")
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_link_at_start(self):
        """Test splitting nodes with link at the start."""
        node = TextNode("[start link](page.html) followed by text", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("start link", TextType.LINK, "page.html"),
            TextNode(" followed by text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_link_at_end(self):
        """Test splitting nodes with link at the end."""
        node = TextNode("Text followed by [end link](page.html)", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("Text followed by ", TextType.TEXT),
            TextNode("end link", TextType.LINK, "page.html"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_empty_link_text(self):
        """Test splitting nodes with empty link text."""
        node = TextNode("Text with [](page.html) empty text", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("", TextType.LINK, "page.html"),
            TextNode(" empty text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_empty_url(self):
        """Test splitting nodes with empty URL."""
        node = TextNode("Text with [link text]() empty url", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("link text", TextType.LINK, ""),
            TextNode(" empty url", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_non_text_nodes(self):
        """Test that non-TEXT nodes are passed through unchanged."""
        nodes = [
            TextNode("Bold text", TextType.BOLD),
            TextNode("Text with [link](page.html)", TextType.TEXT),
            TextNode("Code text", TextType.CODE),
        ]
        result = split_nodes_link(nodes)
        expected = [
            TextNode("Bold text", TextType.BOLD),
            TextNode("Text with ", TextType.TEXT),
            TextNode("link", TextType.LINK, "page.html"),
            TextNode("Code text", TextType.CODE),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_multiple_nodes(self):
        """Test splitting multiple nodes with links."""
        nodes = [
            TextNode("First [link1](url1.html) node", TextType.TEXT),
            TextNode("Second [link2](url2.html) node", TextType.TEXT),
        ]
        result = split_nodes_link(nodes)
        expected = [
            TextNode("First ", TextType.TEXT),
            TextNode("link1", TextType.LINK, "url1.html"),
            TextNode(" node", TextType.TEXT),
            TextNode("Second ", TextType.TEXT),
            TextNode("link2", TextType.LINK, "url2.html"),
            TextNode(" node", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_consecutive_links(self):
        """Test splitting nodes with consecutive links."""
        node = TextNode("[first](page1.html)[second](page2.html)", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("first", TextType.LINK, "page1.html"),
            TextNode("second", TextType.LINK, "page2.html"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_special_characters(self):
        """Test splitting nodes with special characters in link text and URLs."""
        node = TextNode("[link & < >](https://example.com/page?q=1&p=2)", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("link & < >", TextType.LINK, "https://example.com/page?q=1&p=2")
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_unicode_content(self):
        """Test splitting nodes with Unicode characters."""
        node = TextNode("Text [链接](https://example.com/页面.html) more", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("Text ", TextType.TEXT),
            TextNode("链接", TextType.LINK, "https://example.com/页面.html"),
            TextNode(" more", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_mixed_with_images(self):
        """Test that links are split but images are left as text."""
        node = TextNode("[link](page.html) and ![image](img.png)", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("link", TextType.LINK, "page.html"),
            TextNode(" and ![image](img.png)", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_different_protocols(self):
        """Test splitting nodes with different URL protocols."""
        node = TextNode("[HTTP](http://example.com) [HTTPS](https://example.com) [mailto](mailto:test@example.com)", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [
            TextNode("HTTP", TextType.LINK, "http://example.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("HTTPS", TextType.LINK, "https://example.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("mailto", TextType.LINK, "mailto:test@example.com"),
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_link_empty_input_list(self):
        """Test with empty input list."""
        result = split_nodes_link([])
        self.assertEqual(result, [])


class TestSplitNodesImageAndLinkCombined(unittest.TestCase):
    """Test cases for both split_nodes_image and split_nodes_link working together."""

    def test_split_images_then_links(self):
        """Test splitting images first, then links."""
        node = TextNode(
            "Text with ![image](img.png) and [link](page.html)",
            TextType.TEXT,
        )
        
        # First split images
        after_images = split_nodes_image([node])
        expected_after_images = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "img.png"),
            TextNode(" and [link](page.html)", TextType.TEXT),
        ]
        self.assertEqual(after_images, expected_after_images)
        
        # Then split links
        after_links = split_nodes_link(after_images)
        expected_final = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "img.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("link", TextType.LINK, "page.html"),
        ]
        self.assertEqual(after_links, expected_final)

    def test_split_links_then_images(self):
        """Test splitting links first, then images."""
        node = TextNode(
            "Text with [link](page.html) and ![image](img.png)",
            TextType.TEXT,
        )
        
        # First split links
        after_links = split_nodes_link([node])
        expected_after_links = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("link", TextType.LINK, "page.html"),
            TextNode(" and ![image](img.png)", TextType.TEXT),
        ]
        self.assertEqual(after_links, expected_after_links)
        
        # Then split images
        after_images = split_nodes_image(after_links)
        expected_final = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("link", TextType.LINK, "page.html"),
            TextNode(" and ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "img.png"),
        ]
        self.assertEqual(after_images, expected_final)

    def test_complex_mixed_content(self):
        """Test with complex mixed content."""
        node = TextNode(
            "Start ![img1](img1.png) middle [link1](page1.html) more ![img2](img2.png) end [link2](page2.html)",
            TextType.TEXT,
        )
        
        # Split images first
        after_images = split_nodes_image([node])
        # Then split links
        result = split_nodes_link(after_images)
        
        expected = [
            TextNode("Start ", TextType.TEXT),
            TextNode("img1", TextType.IMAGE, "img1.png"),
            TextNode(" middle ", TextType.TEXT),
            TextNode("link1", TextType.LINK, "page1.html"),
            TextNode(" more ", TextType.TEXT),
            TextNode("img2", TextType.IMAGE, "img2.png"),
            TextNode(" end ", TextType.TEXT),
            TextNode("link2", TextType.LINK, "page2.html"),
        ]
        self.assertEqual(result, expected)

    def test_adjacent_images_and_links(self):
        """Test with adjacent images and links."""
        node = TextNode(
            "![image](img.png)[link](page.html)",
            TextType.TEXT,
        )
        
        # Split images first, then links
        after_images = split_nodes_image([node])
        result = split_nodes_link(after_images)
        
        expected = [
            TextNode("image", TextType.IMAGE, "img.png"),
            TextNode("link", TextType.LINK, "page.html"),
        ]
        self.assertEqual(result, expected)

    def test_no_images_or_links(self):
        """Test with text that has neither images nor links."""
        node = TextNode("Just plain text with no markdown", TextType.TEXT)
        
        after_images = split_nodes_image([node])
        after_links = split_nodes_link(after_images)
        
        # Should remain unchanged
        self.assertEqual(after_images, [node])
        self.assertEqual(after_links, [node])

    def test_multiple_nodes_mixed_content(self):
        """Test multiple nodes with mixed images and links."""
        nodes = [
            TextNode("First ![img](img.png) node", TextType.TEXT),
            TextNode("Second [link](page.html) node", TextType.TEXT),
            TextNode("Third ![img2](img2.png) and [link2](page2.html)", TextType.TEXT),
        ]
        
        # Process through both functions
        after_images = split_nodes_image(nodes)
        result = split_nodes_link(after_images)
        
        expected = [
            TextNode("First ", TextType.TEXT),
            TextNode("img", TextType.IMAGE, "img.png"),
            TextNode(" node", TextType.TEXT),
            TextNode("Second ", TextType.TEXT),
            TextNode("link", TextType.LINK, "page.html"),
            TextNode(" node", TextType.TEXT),
            TextNode("Third ", TextType.TEXT),
            TextNode("img2", TextType.IMAGE, "img2.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("link2", TextType.LINK, "page2.html"),
        ]
        self.assertEqual(result, expected)
        
    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        
        nodes = text_to_textnodes(text)
        
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        
        self.assertEqual(nodes, expected)
class TestTextToTextnodes(unittest.TestCase):
    """Test cases for text_to_textnodes function."""

    def test_text_to_textnodes_plain_text(self):
        """Test with plain text (no markdown formatting)."""
        text = "This is just plain text with no formatting"
        result = text_to_textnodes(text)
        expected = [TextNode("This is just plain text with no formatting", TextType.TEXT)]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_empty_text(self):
        """Test with empty text."""
        text = ""
        result = text_to_textnodes(text)
        # Empty text gets filtered out by the split functions
        self.assertEqual(result, [])

    def test_text_to_textnodes_single_italic(self):
        """Test with single italic formatting."""
        text = "This is _italic_ text"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_single_bold(self):
        """Test with single bold formatting."""
        text = "This is **bold** text"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_single_code(self):
        """Test with single code formatting."""
        text = "This is `code` text"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_single_link(self):
        """Test with single link."""
        text = "This is a [link](https://example.com)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://example.com"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_single_image(self):
        """Test with single image."""
        text = "This is an ![image](https://example.com/img.png)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://example.com/img.png"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_multiple_same_type(self):
        """Test with multiple instances of the same formatting type."""
        text = "This has **bold1** and **bold2** text"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This has ", TextType.TEXT),
            TextNode("bold1", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("bold2", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_mixed_formatting(self):
        """Test with mixed formatting types."""
        text = "This has **bold** and _italic_ and `code`"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This has ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_all_types(self):
        """Test with all formatting types in one text."""
        text = "Text with **bold** _italic_ `code` [link](url.com) ![image](img.png)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("Text with ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" ", TextType.TEXT),
            TextNode("link", TextType.LINK, "url.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "img.png"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_adjacent_formatting(self):
        """Test with adjacent formatting (no spaces between)."""
        text = "**bold**_italic_`code`"
        result = text_to_textnodes(text)
        expected = [
            TextNode("bold", TextType.BOLD),
            TextNode("italic", TextType.ITALIC),
            TextNode("code", TextType.CODE),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_formatting_at_boundaries(self):
        """Test with formatting at start and end of text."""
        text = "**start bold** middle _end italic_"
        result = text_to_textnodes(text)
        expected = [
            TextNode("start bold", TextType.BOLD),
            TextNode(" middle ", TextType.TEXT),
            TextNode("end italic", TextType.ITALIC),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_only_formatting(self):
        """Test with text that is only formatting (no plain text)."""
        text = "**bold**"
        result = text_to_textnodes(text)
        expected = [TextNode("bold", TextType.BOLD)]
        self.assertEqual(result, expected)


    def test_text_to_textnodes_special_characters(self):
        """Test with special characters in formatted text."""
        text = "**bold & < >** and `code & < >`"
        result = text_to_textnodes(text)
        expected = [
            TextNode("bold & < >", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("code & < >", TextType.CODE),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_unicode_content(self):
        """Test with Unicode characters."""
        text = "**粗体** _斜体_ `代码` [链接](网址.com) ![图片](图片.png)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("粗体", TextType.BOLD),
            TextNode(" ", TextType.TEXT),
            TextNode("斜体", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("代码", TextType.CODE),
            TextNode(" ", TextType.TEXT),
            TextNode("链接", TextType.LINK, "网址.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("图片", TextType.IMAGE, "图片.png"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_complex_real_world_example(self):
        """Test with a complex real-world example."""
        text = "This is **text** with an *italic* word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an *italic* word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_malformed_formatting(self):
        """Test with malformed formatting that should raise errors."""
        # Unmatched delimiters should raise ValueError
        malformed_cases = [
            "This has **unmatched bold",
            "This has _unmatched italic",
            "This has `unmatched code",
        ]
        
        for text in malformed_cases:
            with self.subTest(text=text):
                with self.assertRaises(ValueError) as context:
                    text_to_textnodes(text)
                self.assertEqual(str(context.exception), "invalid markdown, formatted section not closed")

    def test_text_to_textnodes_links_and_images_together(self):
        """Test with both links and images in the same text."""
        text = "Check out this [website](https://example.com) and this ![cool image](image.png)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("Check out this ", TextType.TEXT),
            TextNode("website", TextType.LINK, "https://example.com"),
            TextNode(" and this ", TextType.TEXT),
            TextNode("cool image", TextType.IMAGE, "image.png"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_multiple_links_and_images(self):
        """Test with multiple links and images."""
        text = "[link1](url1.com) ![img1](img1.png) [link2](url2.com) ![img2](img2.png)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("link1", TextType.LINK, "url1.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("img1", TextType.IMAGE, "img1.png"),
            TextNode(" ", TextType.TEXT),
            TextNode("link2", TextType.LINK, "url2.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("img2", TextType.IMAGE, "img2.png"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_formatting_with_links_and_images(self):
        """Test formatting combined with links and images."""
        text = "**Bold text** with [link](url.com) and _italic_ with ![image](img.png)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("Bold text", TextType.BOLD),
            TextNode(" with ", TextType.TEXT),
            TextNode("link", TextType.LINK, "url.com"),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" with ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "img.png"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_whitespace_handling(self):
        """Test with various whitespace scenarios."""
        text = "**bold with spaces** and `code\twith\ttabs` and _italic\nwith\nnewlines_"
        result = text_to_textnodes(text)
        expected = [
            TextNode("bold with spaces", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("code\twith\ttabs", TextType.CODE),
            TextNode(" and ", TextType.TEXT),
            TextNode("italic\nwith\nnewlines", TextType.ITALIC),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_processing_order_verification(self):
        """Test to verify the processing order: italic -> bold -> code -> links -> images."""
        # This text should demonstrate the processing order
        text = "_italic_ **bold** `code` [link](url) ![image](img)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("italic", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" ", TextType.TEXT),
            TextNode("link", TextType.LINK, "url"),
            TextNode(" ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "img"),
        ]
        self.assertEqual(result, expected)

    def test_text_to_textnodes_edge_case_only_delimiters(self):
        """Test with text that contains only delimiters."""
        text = "****"
        result = text_to_textnodes(text)
        # Should result in empty list since empty sections are skipped
        self.assertEqual(result, [])

    def test_text_to_textnodes_mixed_empty_and_content(self):
        """Test with mix of empty and content formatting."""
        text = "**content1****content2**"
        result = text_to_textnodes(text)
        expected = [
            TextNode("content1", TextType.BOLD),
            TextNode("content2", TextType.BOLD),
        ]
        self.assertEqual(result, expected)
        
class TestMarkdownToBlocks(unittest.TestCase):
    """Test cases for markdown_to_blocks function."""

    def test_markdown_to_blocks_simple(self):
        """Test basic block splitting."""
        markdown = "Block 1\n\nBlock 2\n\nBlock 3"
        result = markdown_to_blocks(markdown)
        expected = ["Block 1", "Block 2", "Block 3"]
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_single_block(self):
        """Test with no separators."""
        markdown = "Just one block"
        result = markdown_to_blocks(markdown)
        expected = ["Just one block"]
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_empty_string(self):
        """Test with empty input."""
        markdown = ""
        result = markdown_to_blocks(markdown)
        expected = []
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_strips_whitespace(self):
        """Test that whitespace is stripped from blocks."""
        markdown = "  Block 1  \n\n  Block 2  "
        result = markdown_to_blocks(markdown)
        expected = ["Block 1", "Block 2"]
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_removes_empty_blocks(self):
        """Test that empty blocks are filtered out."""
        markdown = "Block 1\n\n\n\nBlock 2\n\n   \n\nBlock 3"
        result = markdown_to_blocks(markdown)
        expected = ["Block 1", "Block 2", "Block 3"]
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_preserves_single_newlines(self):
        """Test that single newlines within blocks are preserved."""
        markdown = "Line 1\nLine 2\n\nBlock 2\nAnother line"
        result = markdown_to_blocks(markdown)
        expected = ["Line 1\nLine 2", "Block 2\nAnother line"]
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_real_markdown(self):
        """Test with realistic markdown content."""
        markdown = """# Heading

This is a paragraph.

## Another heading

- List item 1
- List item 2

Final paragraph."""
        
        result = markdown_to_blocks(markdown)
        expected = [
            "# Heading",
            "This is a paragraph.",
            "## Another heading", 
            "- List item 1\n- List item 2",
            "Final paragraph."
        ]
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_code_block(self):
        """Test with code blocks."""
        markdown = "Text before\n\n```\ncode here\n```\n\nText after"
        result = markdown_to_blocks(markdown)
        expected = ["Text before", "```\ncode here\n```", "Text after"]
        self.assertEqual(result, expected)

    def test_markdown_to_blocks_only_whitespace(self):
        """Test with only whitespace blocks."""
        markdown = "   \n\n\t\t\n\n   "
        result = markdown_to_blocks(markdown)
        expected = []
        self.assertEqual(result, expected)

if __name__ == "__main__":
    unittest.main()
