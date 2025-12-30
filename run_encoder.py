# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from encoder.core import HtmlEncoder

def main():
    parser = argparse.ArgumentParser(description="Text to HTML Entities Encoder")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Encode
    enc_parser = subparsers.add_parser("encode", help="Escape text for HTML usage")
    enc_parser.add_argument("text", help="Text to encode")
    # Python html.escape quotes " by default if quote=True.

    # Decode
    dec_parser = subparsers.add_parser("decode", help="Unescape HTML entities to text")
    dec_parser.add_argument("text", help="Text to decode")

    args = parser.parse_args()

    if args.command == "encode":
        print(HtmlEncoder.encode(args.text))
    elif args.command == "decode":
        print(HtmlEncoder.decode(args.text))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
