# Text to HTML Entities Encoder

A small utility to escape strings for safe inclusion in HTML documents.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Safety**: Escapes `<` `>` `&` `"` `'`.
*   **Bidirectional**: Can also unescape entities back to raw text.
*   **Zero Dependencies**: Uses Python's standard `html` library.

## Usage

```bash
python run_encoder.py [command] [text]
```

### Commands

*   `encode`: Convert special chars to entities.
*   `decode`: Convert entities back to chars.

### Examples

**1. Encode**
```bash
python run_encoder.py encode "<script>alert('xss')</script>"
# Output: &lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;
```

**2. Decode**
```bash
python run_encoder.py decode "Tom &amp; Jerry"
# Output: Tom & Jerry
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
