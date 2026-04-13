from block_types import block_to_block_type, BlockType
from functions import markdown_to_blocks, text_to_textnodes
from htmlnode import ParentNode, LeafNode
import re

def markdown_to_html_node(markdown):
    childNodes = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            childNodes.append(create_paragraph(block))
        if block_type == BlockType.HEADING:
            childNodes.append(create_heading(block))
        if block_type == BlockType.QUOTE:
            childNodes.append(create_quote(block))
        if block_type == BlockType.CODE:
            childNodes.append(create_code(block))
        if block_type == BlockType.UNORDER_LIST:
            childNodes.append(create_ul(block))
        if block_type == BlockType.ORDER_LIST:
            childNodes.append(create_ol(block))
    container = ParentNode("div", childNodes)
    return container



def create_paragraph(text):
    text = text.replace("\n", " ")
    htmlNodes = get_html_nodes(text)
    return ParentNode("p", htmlNodes)

def create_quote(text):
    text = text.replace(">", "")
    text = text.strip()
    htmlNodes = get_html_nodes(text)
    return ParentNode("blockquote", htmlNodes)

def create_code(text):
    text = text.replace("```", "")
    codeNode = LeafNode("code", text)
    return ParentNode("pre", [codeNode])

def create_heading(text):
    
    if text.startswith("###### "): 
        text = text.replace("###### ", "")
        htmlNodes = get_html_nodes(text)
        return ParentNode("h6", htmlNodes)
    if text.startswith("##### "): 
        text = text.replace("##### ", "")
        htmlNodes = get_html_nodes(text)
        return ParentNode("h5", htmlNodes)
    if text.startswith("#### "): 
        text = text.replace("#### ", "")
        htmlNodes = get_html_nodes(text)
        return ParentNode("h4", htmlNodes)
    if text.startswith("### "): 
        text = text.replace("### ", "")
        htmlNodes = get_html_nodes(text)
        return ParentNode("h3", htmlNodes)
    if text.startswith("## "): 
        text = text.replace("## ", "")
        htmlNodes = get_html_nodes(text)
        return ParentNode("h2", htmlNodes)
    if text.startswith("# "): 
        text = text.replace("# ", "")
        htmlNodes = get_html_nodes(text)
        return ParentNode("h1", htmlNodes)
    
def create_ul(text):
    lines = text.splitlines()
    return ParentNode("ul", create_list_items(lines))
    
def create_ol(text):
    lines = text.splitlines()
    return ParentNode("ol", create_list_items(lines))
    
def get_html_nodes(text):
    htmlNodes = []
    textNodes = text_to_textnodes(text)
    for textNode in textNodes:
        htmlNode = textNode.text_node_to_html_node()
        htmlNodes.append(htmlNode)
    return htmlNodes

def create_list_items(lines):
    htmlNodes = []
    for line in lines:
        line = line.replace("- ", "")
        cleaned_text = re.sub(r'^\s*\d+\.\s+', '', line, flags=re.MULTILINE)
        htmlNodes.append(ParentNode("li", get_html_nodes(cleaned_text)))
    return htmlNodes