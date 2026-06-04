# apimask (Python SDK)

Official Python SDK for [ApiMask](https://apimask.dev).

> **Status:** Phase 0 — scaffolding. Resource methods are stubbed and not yet implemented.

## Install

```bash
pip install apimask
```

## Usage

```python
import os
from apimask import ApiMask

client = ApiMask(api_key=os.environ["APIMASK_API_KEY"])

result = client.resume.analyze(resume_text="...")
notes = client.appstore.release_notes(diff="...")

# Async
result = await client.resume.analyze_async(resume_text="...")
```

Built on `httpx` (async-first, with a sync wrapper). Supports Python 3.9+.

## Development

```bash
pip install -e ".[dev]"
ruff check .
pytest
```

## License

MIT © 2026 ApiMask
