# Static Website Generator

A Python-based static site generator that converts Markdown files into HTML websites. This tool processes Markdown content and generates a complete static website with proper HTML structure, CSS styling, and support for various Markdown elements.

## Features

### Markdown Support
- **Headings**: All levels (H1-H6) with `#` syntax
- **Paragraphs**: Regular text blocks
- **Code blocks**: Fenced code blocks with ``` syntax
- **Blockquotes**: Quote blocks with `>` syntax
- **Lists**: Both ordered (numbered) and unordered (bullet) lists
- **Inline formatting**: Support for bold, italic, links, and inline code

### Site Generation
- **Recursive processing**: Automatically processes nested directory structures
- **Template system**: Uses HTML templates with placeholder replacement
- **Static asset copying**: Copies CSS, images, and other static files
- **GitHub Pages ready**: Built-in support for GitHub Pages deployment
- **Configurable base paths**: Support for subdirectory deployments

## Project Structure

```
static-website-generator/
├── src/                    # Source code
│   ├── main.py            # Main application entry point
│   ├── markdown_to_html.py # Markdown to HTML conversion
│   ├── htmlnode.py        # HTML node classes
│   ├── block_types.py     # Markdown block type definitions
│   ├── extract_title.py   # Title extraction from markdown
│   ├── functions.py       # Utility functions
│   └── textnode.py        # Text node processing
├── content/               # Markdown source files
├── static/                # Static assets (CSS, images, etc.)
├── docs/                  # Generated HTML output
├── template.html          # HTML template
├── build.sh              # Production build script
├── main.sh               # Development build script
└── test.sh               # Test runner
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd static-website-generator
```

2. Ensure you have Python 3.6+ installed:
```bash
python3 --version
```

## Usage

### Development Build

For local development with default paths:
```bash
./main.sh
```

Or run directly with Python:
```bash
python3 src/main.py
```

### Production Build

For GitHub Pages deployment:
```bash
./build.sh
```

This builds the site with the correct base path for GitHub Pages hosting.

### Custom Base Path

You can specify a custom base path for deployment:
```bash
python3 src/main.py "/my-custom-path/"
```

## How It Works

### 1. Markdown Processing
The generator processes Markdown files through several stages:

- **Block parsing**: Identifies different types of content blocks (headings, paragraphs, lists, etc.)
- **Block type detection**: Classifies each block using `block_types.py`
- **HTML conversion**: Converts each block to appropriate HTML elements using `markdown_to_html.py`

### 2. HTML Node System
The system uses a hierarchical node structure defined in `htmlnode.py`:

- **HTMLNode**: Base class for all HTML elements
- **LeafNode**: For elements with no children (like `<p>`, `<h1>`, etc.)
- **ParentNode**: For elements containing other elements (like `<div>`, `<ul>`, etc.)

### 3. Template System
- Uses `template.html` as the base template
- Replaces `{{ Title }}` with extracted page title
- Replaces `{{ Content }}` with generated HTML content
- Handles base path replacement for links and assets

### 4. Site Generation Process
1. **Copy static assets**: Copies files from `static/` to `docs/`
2. **Process markdown files**: Recursively processes all `.md` files in `content/`
3. **Generate HTML**: Creates corresponding `.html` files in `docs/`
4. **Apply templates**: Wraps content in the HTML template

## Supported Markdown Elements

### Headings
```markdown
# Heading 1
## Heading 2
### Heading 3
#### Heading 4
##### Heading 5
###### Heading 6
```

### Lists
```markdown
- Unordered list item
- Another item

1. Ordered list item
2. Second item
```

### Code Blocks
```markdown
```
Code block content
```
```

### Blockquotes
```markdown
> This is a quote
> Continued quote
```

### Paragraphs
Regular text paragraphs are automatically detected and wrapped in `<p>` tags.

## Configuration

### Template Customization
Edit `template.html` to customize the HTML structure. The template supports:
- `{{ Title }}`: Replaced with the page title (extracted from first H1)
- `{{ Content }}`: Replaced with the generated HTML content

### Static Assets
Place CSS, images, and other static files in the `static/` directory. They will be copied to the output directory during build.

## Testing

Run the test suite:
```bash
./test.sh
```

Or run individual test files:
```bash
python3 src/test_markdown_to_html.py
python3 src/test_htmlnode.py
python3 src/test_block_types.py
```

## Deployment

### GitHub Pages
1. Run the production build: `./build.sh`
2. Commit and push the `docs/` directory
3. Enable GitHub Pages in repository settings, using `docs/` as the source

### Other Hosting
The generated files in `docs/` can be deployed to any static hosting service.

## Development

### Key Components

- **`main.py`**: Entry point, orchestrates the build process
- **`markdown_to_html.py`**: Core conversion logic with functions like:
  - `markdown_to_html_node()`: Main conversion function
  - `create_paragraph()`, `create_heading()`, etc.: Block-specific converters
- **`htmlnode.py`**: HTML element representation and rendering
- **`block_types.py`**: Markdown block classification
- **`extract_title.py`**: Page title extraction

### Adding New Markdown Features
1. Add new block type to `BlockType` enum in `block_types.py`
2. Update `block_to_block_type()` function to detect the new type
3. Add conversion function in `markdown_to_html.py`
4. Update `markdown_to_html_node()` to handle the new type