Drop a `.py` file here to add a research method; it is imported by `chamber_research.load_plugins()`.

```python
from scripts.chamber_research import method

@method("mysource")
def mysource(query):
    return [dict(source="mysource", title="...", url="https://...", date="2026", excerpt="raw source text")]
```

Use `@method("name", default=False)` to keep it opt-in. Select with `python -m scripts.chamber_ask "q" --research-methods web,mysource`. Plugins run as coordinator code; excerpts must be raw source text, not model summaries.
