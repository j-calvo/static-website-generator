import os
import sys
import shutil
from textnode import TextNode, TextType
from extract_title import extract_title
from markdown_to_html import markdown_to_html_node

def copy_directory_contents(src_dir, dest_dir):
    """
    Recursively copies all contents from source directory to destination directory.
    
    Args:
        src_dir (str): Path to the source directory
        dest_dir (str): Path to the destination directory
    """
    # First, clean the destination directory
    if os.path.exists(dest_dir):
        print(f"Removing existing destination directory: {dest_dir}")
        shutil.rmtree(dest_dir)
    
    # Create the destination directory
    print(f"Creating destination directory: {dest_dir}")
    os.mkdir(dest_dir)
    
    # Check if source directory exists
    if not os.path.exists(src_dir):
        print(f"Source directory does not exist: {src_dir}")
        return
    
    # Start the recursive copy process
    print(f"Starting copy from {src_dir} to {dest_dir}")
    _copy_recursive(src_dir, dest_dir)
    print("Copy operation completed successfully!")

def _copy_recursive(src_dir, dest_dir):
    """
    Helper function to recursively copy directory contents.
    
    Args:
        src_dir (str): Path to the source directory
        dest_dir (str): Path to the destination directory
    """
    # List all items in the source directory
    try:
        items = os.listdir(src_dir)
    except OSError as e:
        print(f"Error reading directory {src_dir}: {e}")
        return
    
    for item in items:
        src_path = os.path.join(src_dir, item)
        dest_path = os.path.join(dest_dir, item)
        
        if os.path.isfile(src_path):
            # It's a file - copy it
            print(f"Copying file: {src_path} -> {dest_path}")
            try:
                shutil.copy(src_path, dest_path)
            except OSError as e:
                print(f"Error copying file {src_path}: {e}")
        else:
            # It's a directory - create it and recurse
            print(f"Creating directory: {dest_path}")
            try:
                os.mkdir(dest_path)
                print(f"Recursing into directory: {src_path}")
                _copy_recursive(src_path, dest_path)
            except OSError as e:
                print(f"Error creating directory {dest_path}: {e}")

def generate_page(from_path, template_path, dest_path, basepath="/"):
    """
    Generate an HTML page from markdown using a template.
    
    Args:
        from_path (str): Path to the markdown file
        template_path (str): Path to the HTML template file
        dest_path (str): Path where the generated HTML should be saved
        basepath (str): Base path for the site (default: "/")
    """
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    # Read the markdown file
    try:
        with open(from_path, 'r', encoding='utf-8') as f:
            markdown_content = f.read()
    except FileNotFoundError:
        print(f"Error: Markdown file not found: {from_path}")
        return
    except Exception as e:
        print(f"Error reading markdown file {from_path}: {e}")
        return
    
    # Read the template file
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
    except FileNotFoundError:
        print(f"Error: Template file not found: {template_path}")
        return
    except Exception as e:
        print(f"Error reading template file {template_path}: {e}")
        return
    
    # Convert markdown to HTML
    try:
        html_node = markdown_to_html_node(markdown_content)
        html_content = html_node.to_html()
    except Exception as e:
        print(f"Error converting markdown to HTML: {e}")
        return
    
    # Extract title
    try:
        title = extract_title(markdown_content)
    except ValueError as e:
        print(f"Error extracting title: {e}")
        return
    
    # Replace placeholders in template
    final_html = template_content.replace("{{ Title }}", title)
    final_html = final_html.replace("{{ Content }}", html_content)
    
    # Replace basepath in links and assets
    # Ensure basepath ends with / if it's not just "/"
    if basepath != "/" and not basepath.endswith("/"):
        basepath = basepath + "/"
    
    # Replace href="/ with href="{basepath}
    final_html = final_html.replace('href="/', f'href="{basepath}')
    
    # Replace src="/ with src="{basepath}
    final_html = final_html.replace('src="/', f'src="{basepath}')
    
    # Create destination directory if it doesn't exist
    dest_dir = os.path.dirname(dest_path)
    if dest_dir and not os.path.exists(dest_dir):
        print(f"Creating destination directory: {dest_dir}")
        os.makedirs(dest_dir)
    
    # Write the final HTML to file
    try:
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(final_html)
        print(f"Successfully generated page: {dest_path}")
    except Exception as e:
        print(f"Error writing HTML file {dest_path}: {e}")

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath="/"):
    """
    Recursively generate HTML pages from all markdown files in a directory.
    
    Args:
        dir_path_content (str): Path to the content directory containing markdown files
        template_path (str): Path to the HTML template file
        dest_dir_path (str): Path to the destination directory for generated HTML files
        basepath (str): Base path for the site (default: "/")
    """
    print(f"Generating pages recursively from {dir_path_content} to {dest_dir_path}")
    print(f"Using basepath: {basepath}")
    
    # Check if content directory exists
    if not os.path.exists(dir_path_content):
        print(f"Content directory does not exist: {dir_path_content}")
        return
    
    # Check if template exists
    if not os.path.exists(template_path):
        print(f"Template file does not exist: {template_path}")
        return
    
    # Create destination directory if it doesn't exist
    if not os.path.exists(dest_dir_path):
        print(f"Creating destination directory: {dest_dir_path}")
        os.makedirs(dest_dir_path)
    
    # Start recursive processing using the same pattern as _copy_recursive
    _generate_pages_recursive_helper(dir_path_content, template_path, dest_dir_path, dir_path_content, basepath)
    print("Recursive page generation completed!")

def _generate_pages_recursive_helper(current_content_dir, template_path, dest_dir_path, original_content_dir, basepath):
    """
    Helper function for recursive page generation, modeled after _copy_recursive.
    
    Args:
        current_content_dir (str): Current content directory being processed
        template_path (str): Path to the HTML template file
        dest_dir_path (str): Base destination directory
        original_content_dir (str): Original content directory (for calculating relative paths)
        basepath (str): Base path for the site
    """
    # List all items in the current directory (same pattern as _copy_recursive)
    try:
        items = os.listdir(current_content_dir)
    except OSError as e:
        print(f"Error reading directory {current_content_dir}: {e}")
        return
    
    for item in items:
        src_path = os.path.join(current_content_dir, item)
        
        if os.path.isfile(src_path):
            # Check if it's a markdown file
            if item.lower().endswith('.md'):
                # Calculate relative path from original content directory
                rel_path = os.path.relpath(src_path, original_content_dir)
                
                # Change .md extension to .html
                html_filename = os.path.splitext(rel_path)[0] + '.html'
                
                # Create destination path
                dest_file_path = os.path.join(dest_dir_path, html_filename)
                
                # Use the existing generate_page function with basepath
                generate_page(src_path, template_path, dest_file_path, basepath)
            else:
                print(f"Skipping non-markdown file: {src_path}")
        
        else:
            # It's a directory - create corresponding directory in destination and recurse
            # (same pattern as _copy_recursive)
            rel_dir_path = os.path.relpath(src_path, original_content_dir)
            dest_subdir_path = os.path.join(dest_dir_path, rel_dir_path)
            
            if not os.path.exists(dest_subdir_path):
                print(f"Creating subdirectory: {dest_subdir_path}")
                os.makedirs(dest_subdir_path)
            
            print(f"Recursing into directory: {src_path}")
            # Recursive call (same pattern as _copy_recursive)
            _generate_pages_recursive_helper(src_path, template_path, dest_dir_path, original_content_dir, basepath)

def main():
    print("Starting static site generator...")
    
    # Get basepath from command line arguments
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
        print(f"Using basepath from command line: {basepath}")
    else:
        print(f"No basepath provided, using default: {basepath}")
    
    # Define source and destination directories
    static_dir = "static"
    dest_dir = "docs"  # Changed from "public" to "docs" for GitHub Pages
    content_dir = "content"
    template_file = "template.html"
    
    print(f"\nCopying static assets from '{static_dir}' to '{dest_dir}'...")
    
    # Copy all contents from static to docs (reusing existing function)
    copy_directory_contents(static_dir, dest_dir)
    
    # Generate all pages recursively with basepath (replacing individual generate_page calls)
    print(f"\nGenerating pages from '{content_dir}' using '{template_file}'...")
    generate_pages_recursive(content_dir, template_file, dest_dir, basepath)
    
    print("\nStatic site generation completed!")

if __name__ == "__main__":
    main()