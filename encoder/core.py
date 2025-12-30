# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import html

class HtmlEncoder:
    @staticmethod
    def encode(text, quote=True):
        """Encodes text to HTML entities."""
        return html.escape(text, quote=quote)

    @staticmethod
    def decode(text):
        """Decodes HTML entities back to text."""
        return html.unescape(text)

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
