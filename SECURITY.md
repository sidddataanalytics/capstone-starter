# Security

This is a learning project. Two rules apply to everything in it.

## 1. No secrets in the repository

- Never commit API keys, passwords, tokens or connection strings.
- Real values go in a local `.env` file, which `.gitignore` excludes.
  `.env.example` shows the names only, with no values.
- If a secret is committed by mistake, treat it as leaked: revoke or
  rotate it at the provider first, then remove it from the repository.
  Deleting the file is not enough, because git keeps the history.

## 2. Public or synthetic data only

- Use only data that is publicly available and licensed for this use,
  or data you generated yourself (synthetic).
- No personal data, and no employer or client data of any kind.
- Record every data source and its licence in `docs/05_responsible_ai.md`.

## Reporting a problem

If you find a secret or private data in this repository, open an issue
that says *where* it is without copying the value itself.
