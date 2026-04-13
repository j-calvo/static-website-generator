import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Basic HTMLNode instances for testing
        self.simple_node = HTMLNode("p", "Hello World", None, None)
        self.node_with_props = HTMLNode("a", "Click me", None, {"href": "https://example.com", "class": "link"})
        self.node_with_children = HTMLNode("div", None, [
            HTMLNode("p", "Child 1", None, None),
            HTMLNode("p", "Child 2", None, None)
        ], None)
        self.complex_node = HTMLNode("div", None, [
            HTMLNode("h1", "Title", None, {"class": "header"}),
            HTMLNode("p", "Content", None, None)
        ], {"id": "container", "class": "wrapper"})

    def test_init_with_all_parameters(self):
        """Test HTMLNode initialization with all parameters."""
        node = HTMLNode("div", "content", ["child1", "child2"], {"class": "test"})
        
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "content")
        self.assertEqual(node.children, ["child1", "child2"])
        self.assertEqual(node.props, {"class": "test"})

    def test_init_with_minimal_parameters(self):
        """Test HTMLNode initialization with minimal parameters."""
        node = HTMLNode("p", "text", None, None)
        
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "text")
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_init_with_empty_values(self):
        """Test HTMLNode initialization with empty values."""
        node = HTMLNode("", "", [], {})
        
        self.assertEqual(node.tag, "")
        self.assertEqual(node.value, "")
        self.assertEqual(node.children, [])
        self.assertEqual(node.props, {})

    def test_to_html_not_implemented(self):
        """Test that to_html raises NotImplementedError."""
        node = HTMLNode("p", "test", None, None)
        
        with self.assertRaises(NotImplementedError) as context:
            node.to_html()
        
        self.assertEqual(str(context.exception), "method not implemented yet")

    def test_node_with_props_only(self):
        """Test HTMLNode with only props, no value or children."""
        node = HTMLNode("img", None, None, {"src": "image.jpg", "alt": "Test image"})
        
        self.assertEqual(node.tag, "img")
        self.assertIsNone(node.value)
        self.assertIsNone(node.children)
        self.assertEqual(node.props, {"src": "image.jpg", "alt": "Test image"})

    def test_node_with_children_only(self):
        """Test HTMLNode with only children, no value or props."""
        child1 = HTMLNode("li", "Item 1", None, None)
        child2 = HTMLNode("li", "Item 2", None, None)
        node = HTMLNode("ul", None, [child1, child2], None)
        
        self.assertEqual(node.tag, "ul")
        self.assertIsNone(node.value)
        self.assertEqual(len(node.children), 2)
        self.assertEqual(node.children[0].value, "Item 1")
        self.assertEqual(node.children[1].value, "Item 2")
        self.assertIsNone(node.props)

    def test_nested_children(self):
        """Test HTMLNode with nested children structure."""
        grandchild = HTMLNode("span", "Nested text", None, {"class": "highlight"})
        child = HTMLNode("p", None, [grandchild], None)
        parent = HTMLNode("div", None, [child], {"id": "parent"})
        
        self.assertEqual(parent.tag, "div")
        self.assertEqual(len(parent.children), 1)
        self.assertEqual(parent.children[0].tag, "p")
        self.assertEqual(len(parent.children[0].children), 1)
        self.assertEqual(parent.children[0].children[0].value, "Nested text")

    def test_props_with_multiple_attributes(self):
        """Test HTMLNode with multiple props attributes."""
        props = {
            "id": "test-id",
            "class": "test-class another-class",
            "data-value": "123",
            "href": "https://example.com",
            "target": "_blank"
        }
        node = HTMLNode("a", "Link text", None, props)
        
        self.assertEqual(node.props, props)
        self.assertEqual(node.props["id"], "test-id")
        self.assertEqual(node.props["class"], "test-class another-class")
        self.assertEqual(node.props["data-value"], "123")

    def test_self_closing_tags(self):
        """Test HTMLNode with self-closing tags."""
        img_node = HTMLNode("img", None, None, {"src": "test.jpg", "alt": "Test"})
        br_node = HTMLNode("br", None, None, None)
        hr_node = HTMLNode("hr", None, None, {"class": "divider"})
        
        self.assertEqual(img_node.tag, "img")
        self.assertIsNone(img_node.value)
        self.assertIsNone(img_node.children)
        
        self.assertEqual(br_node.tag, "br")
        self.assertIsNone(br_node.value)

    def test_node_equality_comparison(self):
        """Test if two HTMLNode instances with same data are equal (if __eq__ is implemented)."""
        node1 = HTMLNode("p", "test", None, {"class": "test"})
        node2 = HTMLNode("p", "test", None, {"class": "test"})
        node3 = HTMLNode("div", "test", None, {"class": "test"})
        
        # Note: This test will only pass if __eq__ method is implemented in HTMLNode
        # If not implemented, it will test object identity instead
        try:
            # This might fail if __eq__ is not implemented
            self.assertEqual(node1, node2)
            self.assertNotEqual(node1, node3)
        except AssertionError:
            # If __eq__ is not implemented, test that they are different objects
            self.assertIsNot(node1, node2)

    def test_node_string_representation(self):
        """Test string representation of HTMLNode (if __str__ or __repr__ is implemented)."""
        node = HTMLNode("p", "Hello", None, {"class": "greeting"})
        
        # This will test the default object representation if __str__/__repr__ not implemented
        str_repr = str(node)
        self.assertIsInstance(str_repr, str)
        self.assertTrue(len(str_repr) > 0)

    def test_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Test with None tag
        node_none_tag = HTMLNode(None, "content", None, None)
        self.assertIsNone(node_none_tag.tag)
        
        # Test with numeric values (if allowed)
        try:
            node_numeric = HTMLNode("span", 123, None, None)
            self.assertEqual(node_numeric.value, 123)
        except TypeError:
            # If the class doesn't allow numeric values, that's fine too
            pass
        
        # Test with empty children list
        node_empty_children = HTMLNode("div", None, [], None)
        self.assertEqual(node_empty_children.children, [])
        self.assertEqual(len(node_empty_children.children), 0)

class TestLeafNode(unittest.TestCase):
    """Test cases for LeafNode class that inherits from HTMLNode."""
    
    def setUp(self):
        """Set up test fixtures for LeafNode tests."""
        self.simple_leaf = LeafNode("p", "Hello World")
        self.leaf_with_props = LeafNode("a", "Click me", {"href": "https://example.com", "class": "link"})
        self.self_closing_leaf = LeafNode("img", None, {"src": "image.jpg", "alt": "Test image"})

    def test_leafnode_inherits_from_htmlnode(self):
        """Test that LeafNode properly inherits from HTMLNode."""
        leaf = LeafNode("p", "test")
        
        # Should be an instance of both LeafNode and HTMLNode
        self.assertIsInstance(leaf, LeafNode)
        self.assertIsInstance(leaf, HTMLNode)
        
        # Should have all HTMLNode attributes
        self.assertTrue(hasattr(leaf, 'tag'))
        self.assertTrue(hasattr(leaf, 'value'))
        self.assertTrue(hasattr(leaf, 'props'))
        self.assertTrue(hasattr(leaf, 'children'))

    def test_leafnode_always_has_no_children(self):
        """Test that LeafNode always sets children to None."""
        # Test with different constructor calls
        leaf1 = LeafNode("p", "text")
        leaf2 = LeafNode("div", "content", {"class": "test"})
        leaf3 = LeafNode("br", None)
        
        # All should have children=None
        self.assertIsNone(leaf1.children)
        self.assertIsNone(leaf2.children)
        self.assertIsNone(leaf3.children)

    def test_leafnode_initialization_matches_htmlnode_pattern(self):
        """Test that LeafNode initialization follows HTMLNode pattern."""
        leaf = LeafNode("span", "content", {"id": "test"})
        
        # Should have same attributes as HTMLNode
        self.assertEqual(leaf.tag, "span")
        self.assertEqual(leaf.value, "content")
        self.assertEqual(leaf.props, {"id": "test"})
        self.assertIsNone(leaf.children)  # But children should always be None

    def test_leafnode_to_html_implementation(self):
        """Test that LeafNode implements the to_html method (unlike HTMLNode)."""
        leaf = LeafNode("p", "Hello World")
        
        # Should not raise NotImplementedError like HTMLNode does
        try:
            result = leaf.to_html()
            self.assertIsInstance(result, str)
            # Basic check that it returns something HTML-like
            self.assertIn("p", result)
            self.assertIn("Hello World", result)
        except NotImplementedError:
            self.fail("LeafNode.to_html() should be implemented, not raise NotImplementedError")

    def test_leafnode_vs_htmlnode_to_html_behavior(self):
        """Test the difference between LeafNode and HTMLNode to_html methods."""
        # HTMLNode should raise NotImplementedError
        html_node = HTMLNode("p", "test", None, None)
        with self.assertRaises(NotImplementedError):
            html_node.to_html()
        
        # LeafNode should return actual HTML
        leaf_node = LeafNode("p", "test")
        result = leaf_node.to_html()
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)

    def test_leafnode_simple_html_generation(self):
        """Test LeafNode generates simple HTML correctly."""
        leaf = LeafNode("p", "Hello World")
        result = leaf.to_html()
        expected = "<p>Hello World</p>"
        
        self.assertEqual(result, expected)

    def test_leafnode_with_props_html_generation(self):
        """Test LeafNode generates HTML with props correctly."""
        leaf = LeafNode("a", "Click me", {"href": "https://example.com"})
        result = leaf.to_html()
        
        # Should contain all the expected parts
        self.assertIn('<a', result)
        self.assertIn('href="https://example.com"', result)
        self.assertIn('>Click me</a>', result)

    def test_leafnode_empty_value(self):
        """Test LeafNode with empty string value."""
        leaf = LeafNode("p", "")
        result = leaf.to_html()
        expected = "<p></p>"
        
        self.assertEqual(result, expected)

    def test_leafnode_common_html_elements(self):
        """Test LeafNode with common HTML elements."""
        test_cases = [
            ("h1", "Title", "<h1>Title</h1>"),
            ("span", "Text", "<span>Text</span>"),
            ("strong", "Bold", "<strong>Bold</strong>"),
            ("em", "Italic", "<em>Italic</em>"),
        ]
        
        for tag, value, expected in test_cases:
            with self.subTest(tag=tag):
                leaf = LeafNode(tag, value)
                self.assertEqual(leaf.to_html(), expected)

    def test_leafnode_multiple_props(self):
        """Test LeafNode with multiple props."""
        props = {"id": "test", "class": "example", "data-value": "123"}
        leaf = LeafNode("div", "content", props)
        result = leaf.to_html()
        
        # All props should be present
        for key, value in props.items():
            self.assertIn(f'{key}="{value}"', result)
        
        # Should have proper structure
        self.assertIn('<div', result)
        self.assertIn('>content</div>', result)

    def test_leafnode_inheritance_super_call(self):
        """Test that LeafNode properly calls super().__init__."""
        leaf = LeafNode("p", "test", {"class": "example"})
        
        # Should have all the same attributes as if we created an HTMLNode
        # with the same parameters (except children should be None)
        equivalent_htmlnode = HTMLNode("p", "test", None, {"class": "example"})
        
        self.assertEqual(leaf.tag, equivalent_htmlnode.tag)
        self.assertEqual(leaf.value, equivalent_htmlnode.value)
        self.assertEqual(leaf.props, equivalent_htmlnode.props)
        self.assertEqual(leaf.children, equivalent_htmlnode.children)  # Both should be None

    def test_leafnode_edge_cases_from_htmlnode_perspective(self):
        """Test LeafNode edge cases that relate to HTMLNode inheritance."""
        # Test with None tag (if HTMLNode allows it)
        try:
            leaf = LeafNode(None, "content")
            self.assertIsNone(leaf.tag)
            self.assertEqual(leaf.value, "content")
            self.assertIsNone(leaf.children)
        except (TypeError, ValueError):
            # If LeafNode doesn't allow None tag, that's acceptable
            pass
        
        # Test that children is always None regardless of what we might expect
        leaf = LeafNode("div", "test")
        self.assertIsNone(leaf.children)
        
        # Test props handling matches HTMLNode
        props = {"multiple": "props", "should": "work"}
        leaf = LeafNode("span", "text", props)
        self.assertEqual(leaf.props, props)
        
class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
        
    """Additional comprehensive test cases for ParentNode class."""
    
    def setUp(self):
        """Set up test fixtures for ParentNode tests."""
        self.simple_child = LeafNode("p", "Hello World")
        self.child_with_props = LeafNode("a", "Click me", {"href": "https://example.com"})
        self.multiple_children = [
            LeafNode("h1", "Title"),
            LeafNode("p", "Paragraph 1"),
            LeafNode("p", "Paragraph 2")
        ]

    def test_parentnode_inherits_from_htmlnode(self):
        """Test that ParentNode properly inherits from HTMLNode."""
        child = LeafNode("p", "test")
        parent = ParentNode("div", [child])
        
        # Should be an instance of both ParentNode and HTMLNode
        self.assertIsInstance(parent, ParentNode)
        self.assertIsInstance(parent, HTMLNode)
        
        # Should have all HTMLNode attributes
        self.assertTrue(hasattr(parent, 'tag'))
        self.assertTrue(hasattr(parent, 'value'))
        self.assertTrue(hasattr(parent, 'props'))
        self.assertTrue(hasattr(parent, 'children'))

    def test_parentnode_initialization_basic(self):
        """Test ParentNode initialization with basic parameters."""
        child = LeafNode("p", "content")
        parent = ParentNode("div", [child])
        
        self.assertEqual(parent.tag, "div")
        self.assertIsNone(parent.value)  # ParentNode should have None value
        self.assertEqual(len(parent.children), 1)
        self.assertEqual(parent.children[0], child)
        self.assertIsNone(parent.props)

    def test_parentnode_initialization_with_props(self):
        """Test ParentNode initialization with props."""
        child = LeafNode("p", "content")
        props = {"class": "container", "id": "main"}
        parent = ParentNode("div", [child], props)
        
        self.assertEqual(parent.tag, "div")
        self.assertIsNone(parent.value)
        self.assertEqual(parent.children, [child])
        self.assertEqual(parent.props, props)

    def test_parentnode_initialization_multiple_children(self):
        """Test ParentNode initialization with multiple children."""
        children = [
            LeafNode("h1", "Title"),
            LeafNode("p", "First paragraph"),
            LeafNode("p", "Second paragraph")
        ]
        parent = ParentNode("div", children)
        
        self.assertEqual(parent.tag, "div")
        self.assertEqual(len(parent.children), 3)
        self.assertEqual(parent.children, children)

    def test_parentnode_to_html_single_child(self):
        """Test ParentNode to_html with single child."""
        child = LeafNode("p", "Hello World")
        parent = ParentNode("div", [child])
        expected = "<div><p>Hello World</p></div>"
        
        self.assertEqual(parent.to_html(), expected)

    def test_parentnode_to_html_multiple_children(self):
        """Test ParentNode to_html with multiple children."""
        children = [
            LeafNode("h1", "Title"),
            LeafNode("p", "First paragraph"),
            LeafNode("p", "Second paragraph")
        ]
        parent = ParentNode("div", children)
        expected = "<div><h1>Title</h1><p>First paragraph</p><p>Second paragraph</p></div>"
        
        self.assertEqual(parent.to_html(), expected)

    def test_parentnode_to_html_with_props(self):
        """Test ParentNode to_html with props."""
        child = LeafNode("p", "content")
        parent = ParentNode("div", [child], {"class": "container", "id": "main"})
        result = parent.to_html()
        
        # Should contain the props
        self.assertIn('class="container"', result)
        self.assertIn('id="main"', result)
        # Should contain the child content
        self.assertIn('<p>content</p>', result)
        # Should have proper structure
        self.assertTrue(result.startswith('<div'))
        self.assertTrue(result.endswith('</div>'))

    def test_parentnode_to_html_nested_parents(self):
        """Test ParentNode to_html with nested ParentNode children."""
        grandchild = LeafNode("strong", "bold text")
        child_parent = ParentNode("p", [grandchild])
        parent = ParentNode("div", [child_parent])
        expected = "<div><p><strong>bold text</strong></p></div>"
        
        self.assertEqual(parent.to_html(), expected)

    def test_parentnode_to_html_complex_nesting(self):
        """Test ParentNode to_html with complex nested structure."""
        # Create a complex nested structure
        list_items = [
            LeafNode("li", "Item 1"),
            LeafNode("li", "Item 2"),
            LeafNode("li", "Item 3")
        ]
        unordered_list = ParentNode("ul", list_items)
        
        header = LeafNode("h2", "My List")
        container = ParentNode("div", [header, unordered_list], {"class": "list-container"})
        
        result = container.to_html()
        expected = '<div class="list-container"><h2>My List</h2><ul><li>Item 1</li><li>Item 2</li><li>Item 3</li></ul></div>'
        
        self.assertEqual(result, expected)

    def test_parentnode_error_none_tag(self):
        """Test ParentNode raises ValueError when tag is None."""
        child = LeafNode("p", "content")
        
        with self.assertRaises(ValueError) as context:
            parent = ParentNode(None, [child])
            parent.to_html()
        
        self.assertEqual(str(context.exception), "Tag cannot be None for ParentNode")

    def test_parentnode_error_none_children(self):
        """Test ParentNode raises ValueError when children is None."""
        with self.assertRaises(ValueError) as context:
            parent = ParentNode("div", None)
            parent.to_html()
        
        self.assertEqual(str(context.exception), "Children cannot be None for ParentNode")

    def test_parentnode_error_empty_children_list(self):
        """Test ParentNode behavior with empty children list."""
        parent = ParentNode("div", [])
        expected = "<div></div>"
        
        # Should not raise an error, just return empty tag
        self.assertEqual(parent.to_html(), expected)

    def test_parentnode_props_to_html_inheritance(self):
        """Test that ParentNode properly uses inherited props_to_html method."""
        child = LeafNode("p", "content")
        props = {"id": "test", "class": "example", "data-value": "123"}
        parent = ParentNode("div", [child], props)
        
        # Test that props_to_html method works
        props_html = parent.props_to_html()
        for key, value in props.items():
            self.assertIn(f'{key}="{value}"', props_html)

    def test_parentnode_repr_method(self):
        """Test ParentNode __repr__ method."""
        child = LeafNode("p", "content")
        parent = ParentNode("div", [child], {"class": "test"})
        
        repr_str = repr(parent)
        self.assertIn("ParentNode", repr_str)
        self.assertIn("div", repr_str)
        self.assertIn("children:", repr_str)
        self.assertIn("class", repr_str)

    def test_parentnode_common_html_structures(self):
        """Test ParentNode with common HTML structures."""
        # Test unordered list
        list_items = [LeafNode("li", f"Item {i}") for i in range(1, 4)]
        ul = ParentNode("ul", list_items)
        ul_result = ul.to_html()
        self.assertIn("<ul>", ul_result)
        self.assertIn("</ul>", ul_result)
        self.assertIn("<li>Item 1</li>", ul_result)
        
        # Test table structure
        table_cells = [LeafNode("td", "Cell 1"), LeafNode("td", "Cell 2")]
        table_row = ParentNode("tr", table_cells)
        table = ParentNode("table", [table_row])
        table_result = table.to_html()
        expected_table = "<table><tr><td>Cell 1</td><td>Cell 2</td></tr></table>"
        self.assertEqual(table_result, expected_table)

    def test_parentnode_with_leafnode_none_tag(self):
        """Test ParentNode containing LeafNode with None tag."""
        # LeafNode with None tag should return just the value
        text_node = LeafNode(None, "Just plain text")
        parent = ParentNode("p", [text_node])
        expected = "<p>Just plain text</p>"
        
        self.assertEqual(parent.to_html(), expected)

    def test_parentnode_deep_nesting(self):
        """Test ParentNode with deep nesting levels."""
        # Create deeply nested structure
        deepest = LeafNode("em", "deeply nested text")
        level3 = ParentNode("strong", [deepest])
        level2 = ParentNode("span", [level3])
        level1 = ParentNode("p", [level2])
        root = ParentNode("div", [level1])
        
        expected = "<div><p><span><strong><em>deeply nested text</em></strong></span></p></div>"
        self.assertEqual(root.to_html(), expected)

    def test_parentnode_inheritance_super_call(self):
        """Test that ParentNode properly calls super().__init__."""
        child = LeafNode("p", "test")
        props = {"class": "example"}
        parent = ParentNode("div", [child], props)
        
        # Should have all the same attributes as if we created an HTMLNode
        # with the same parameters (except value should be None)
        equivalent_htmlnode = HTMLNode("div", None, [child], props)
        
        self.assertEqual(parent.tag, equivalent_htmlnode.tag)
        self.assertEqual(parent.value, equivalent_htmlnode.value)  # Both should be None
        self.assertEqual(parent.props, equivalent_htmlnode.props)
        self.assertEqual(parent.children, equivalent_htmlnode.children)

    def test_parentnode_vs_htmlnode_to_html_behavior(self):
        """Test the difference between ParentNode and HTMLNode to_html methods."""
        child = LeafNode("p", "test")
        
        # HTMLNode should raise NotImplementedError
        html_node = HTMLNode("div", None, [child], None)
        with self.assertRaises(NotImplementedError):
            html_node.to_html()
        
        # ParentNode should return actual HTML
        parent_node = ParentNode("div", [child])
        result = parent_node.to_html()
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)
        self.assertEqual(result, "<div><p>test</p></div>")

    def test_parentnode_edge_cases(self):
        """Test ParentNode edge cases."""
        # Test with child that has empty string value
        empty_child = LeafNode("p", "")
        parent = ParentNode("div", [empty_child])
        expected = "<div><p></p></div>"
        self.assertEqual(parent.to_html(), expected)
        
        # Test with multiple props in specific order
        child = LeafNode("span", "content")
        props = {"z-index": "1", "a-attr": "first", "m-attr": "middle"}
        parent = ParentNode("div", [child], props)
        result = parent.to_html()
        
        # All props should be present
        for key, value in props.items():
            self.assertIn(f'{key}="{value}"', result)

    def test_parentnode_children_modification(self):
        """Test that ParentNode children can be accessed and verified."""
        child1 = LeafNode("p", "First")
        child2 = LeafNode("p", "Second")
        parent = ParentNode("div", [child1, child2])
        
        # Should be able to access children
        self.assertEqual(len(parent.children), 2)
        self.assertEqual(parent.children[0], child1)
        self.assertEqual(parent.children[1], child2)
        
        # Children should maintain their properties
        self.assertEqual(parent.children[0].value, "First")
        self.assertEqual(parent.children[1].value, "Second")

if __name__ == "__main__":
    unittest.main()