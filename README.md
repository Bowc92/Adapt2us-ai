# ADAPT2US AI

## ADAPT2US AI development foundation
Standalone ADAPT2US product using shared framework v1.1. See [architecture](docs/ARCHITECTURE.md), [implementation status](docs/STATUS.md), and [development rules](AGENTS.md).

Python 3.10+; run from repository root:
```sh
python -m unittest discover -s tests -v
``
Local prototype: `adapt2us_ai/core.py`. Synthetic data only; not a hosted or authenticated service. Tests not yet verified as executed. Proposed commercial product, no deployment or paid resources. Public visibility does not itself grant an open-source license. No private data or credentials in Git.

## Local Lemonade runtime
Install Lemonade Server from https://github.com/lemonade-sdk/lemonade and download a local chat model using its model manager. Review each model's license. Run the server on loopback, then run from this checkout:

```sh
python -m adapt2us_ai models
printf 'Hello' | python -m adapt2us_ai chat --model YOUR_LOCAL_MODEL_ID
````
The default port is 13305; set LEMONADE_PORT for an older or custom installation. If your local server requires authentication, set LEMONADE_API_KEY through your local environment; do not commit it. The adapter accepts only downloaded chat models with permitted local recipes, rejects cloud providers and collections, does not execute tools or download models, and never uses HTTP proxies or redirects. This command is local to your PC; it does not connect Cloudflare to your workstation.

Verification 2026-12-14: 8 Python unit and loopback mock HTTP tests passed against matching Git blobs; real model inference and website connection not exercised. No paid dependency or hardware provisioning.
