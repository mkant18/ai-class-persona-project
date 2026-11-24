Drop a `.py` file here to add a research method; it is imported by `chamber_research.load_plugins()`.

```python
from scripts.chamber_research import method

@method("mysource")
def mysource(query):
    return [dict(source="mysource", title="...", url="https://...", date="2026", excerpt="raw source text")]
```

Use `@method("name", default=False)` to keep it opt-in. Historical: methods were selected with `python -m scripts.chamber_ask "q" --research-methods web,mysource`; that question route was retired on 2026-11-19 (P02) and now refuses with exit 2. No active operator selects research methods until a reviewed research/evidence connection is authorized. Plugins run as coordinator code; excerpts must be raw source text, not model summaries.

The shared `_get` transport accepts HTTP(S) domain URLs only. Every DNS answer must be public; connections use the validated numeric addresses while retaining the original Host and TLS hostname checks. Redirects and ambient proxies are disabled. Local aliases, IP literals, credentials and mixed public/private DNS responses are refused. A plugin making its own network calls bypasses this helper and remains trusted coordinator code requiring separate review.
