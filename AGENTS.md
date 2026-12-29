# Repository instructions for AI agents

This repository is primarily a reusable Tarot knowledge and asset library, not a backend/API project by default. Before changing code, read `AI_GUIDE.md` and `CATALOG.json`; select only the data or assets needed for the task.

Do not add, expand, or deploy a backend/API unless the user explicitly asks for a service interface. `server.py` is an optional legacy REST adapter. Keep card knowledge, spreads, rules, assets, and adapters separate.

Do not present project meanings or implementation defaults as universal Tarot rules. Do not invent sources, creators, or permissions; preserve `not_recorded` where provenance or license is unknown. Update schemas, catalog entries, and integrity tests when adding structured content.
