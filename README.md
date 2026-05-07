# Anti-Scam Blocklist

A transparent, community-friendly anti-scam blocklist.

Every blocked domain should have public evidence explaining *why* it was added.

## Structure

```
blocklist.txt          -> Machine-readable domain blocklist
evidence/              -> One folder per domain/case
scripts/build.py       -> Optional generator script
```

## Adding a domain

1. Add a folder under `evidence/`
2. Add screenshots/notes
3. Add the domain to `blocklist.txt`

Example:

```
evidence/fake-paypal-login/
```

## False positives

Open an issue with:
- the domain
- why it should be removed
- supporting evidence

## Philosophy

This project focuses on:
- phishing
- scam sites
- fake investment schemes
- credential theft
- malware delivery

The goal is transparency, not censorship.

## Tips

To disable DNS over HTTPS (DoH), also known as `Use secure DNS` in Chrome, navigate to Settings > Privacy and security > Security, scroll to the `Advanced` section, and toggle off `Use secure DNS` 
