# whatlang

A lightweight CLI tool to detect the natural language of any text input. Pure Python, zero dependencies.

## Features

- **Script-based detection** for CJK, Cyrillic, Arabic, Hindi, Thai, Greek, Hebrew
- **Trigram frequency analysis** for 12 Latin-script languages (English, French, German, Spanish, Italian, Portuguese, Dutch, Turkish, Polish, Swedish, Indonesian, Romanian)
- **JSON output** for scripting and pipelines
- **Batch mode** to process files line by line
- **Zero dependencies** — uses only Python stdlib

## Install

```bash
pip install .
```

Or run directly:

```bash
python -m whatlang.cli detect "Hello world"
```

## Usage

### Detect a single text

```bash
whatlang detect "The quick brown fox jumps over the lazy dog"
```

Output:

```
whatlang

  Text: The quick brown fox jumps over the lazy dog
  Language: English
  Confidence: 85% [████████████████░░░░] (trigram)
```

### Detect from stdin

```bash
echo "Bonjour le monde" | whatlang detect
cat article.txt | whatlang detect --json
```

### Batch process a file

```bash
whatlang batch input.txt
whatlang batch input.txt --json
```

### JSON output

```bash
whatlang detect "Hola mundo" --json
```

```json
{
  "language": "Spanish",
  "confidence": 0.55,
  "method": "trigram"
}
```

## Supported Languages

### Script-based (high confidence)
Chinese, Japanese, Korean, Arabic, Hindi, Thai, Russian, Greek, Hebrew

### Trigram-based
English, French, German, Spanish, Italian, Portuguese, Dutch, Turkish, Polish, Swedish, Indonesian, Romanian

## How It Works

1. **Script detection**: Checks for unique Unicode ranges (CJK, Cyrillic, Arabic, etc.)
2. **Trigram analysis**: Extracts 3-character sequences and compares against known language profiles
3. **Confidence scoring**: Normalized overlap ratio between input trigrams and language profiles

## License

MIT
