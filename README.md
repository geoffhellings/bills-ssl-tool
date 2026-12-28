# Bill's SSL Tool

A single web page for inspecting, checking and converting SSL/TLS certificates. It runs entirely in your browser: no install, no server, and nothing you load leaves your computer.

## Use it

Download [`dist/bills-ssl-tool.html`](dist/bills-ssl-tool.html) and open it in a browser. It works offline.

## What it does

- Reads PEM, DER, PFX/P12, P7B, CSR and private key files
- Checks signatures, chain, key match, expiry, validity limits and hostnames, and says whether a bundle is safe to deploy
- Says whether each certificate and CSR is quantum-safe and meets NSA's algorithm lists: CNSA 1.0 (RSA 3072+ or P-384, with SHA-384) or, for ML-DSA, CNSA 2.0 (ML-DSA-87)
- Converts between PEM, DER, CRT, PFX, P7B and KEY
- Builds ready-to-use server files: `fullchain.pem`, `cert.pem`, `chain.pem` and `combined.pem` (HAProxy), in the right order and without the root
- Writes the matching settings for Nginx, Apache, HAProxy, IIS, Tomcat and AWS, filled in with your hostnames and file names
- Generates CSRs, with a new key or one you already have and names filled in from your current certificate, and self-signed certificates
- Signs CSRs with your own CA (RSA, ECDSA or Ed25519) to issue server and client certificates
- Lists the certificates in many files by expiry date, and saves the list as CSV
- Makes calendar reminders (`.ics`) for renewal and expiry dates
- Shows every extension in a certificate or CSR, and the raw ASN.1 structure
- Compares a renewal with the certificate it replaces
- Shows the matching OpenSSL commands, for Bash or Windows PowerShell
- Prints a report

## Limits

- Supports RSA, ECDSA (P-256, P-384, P-521) and Ed25519. It generates RSA, P-256 and P-384 keys. Other curves, Ed448 and RSA-PSS keys are refused with a message.
- Reads, checks and matches ML-DSA (post-quantum) certificates, CSRs and keys, but does not generate them. SLH-DSA files are recognised by name only.
- It works offline, so it cannot check revocation or whether a CA is publicly trusted.

## Change it

Edit `src/index.html`, then build with Python 3 (no packages needed):

```
python build.py
```

The build adds the fonts and node-forge, plus a security policy that lets only the page's own two scripts run and blocks all network access. Don't edit the file in `dist` by hand: a changed script no longer matches the policy and the browser will refuse to run it.

## Licenses

This project is under the [MIT License](LICENSE). It includes:

- [node-forge](https://github.com/digitalbazaar/forge) 1.4.6, under the BSD 3-Clause License or GPL 2.0 ([text](vendor/forge-LICENSE))
- [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) and [Fraunces](https://github.com/undercasetype/Fraunces), under the [SIL Open Font License 1.1](https://openfontlicense.org) ([text](vendor/OFL.txt))
