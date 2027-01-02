"""Render plain-text content safely as HTML."""
from html import escape

def render_content(content):
    return "<article><h1>" + escape(content["title"]) + "</h1><p>" + escape(content["body"]) + "</p></article>"
