# Open chat

An independent browser client with no required packages, no build step and no database. The [MIT license](LICENSE) covers the new files in this directory only. It grants no rights to company marks, model weights, server access or other projects.

Run `python -m http.server 4289 --bind 127.0.0.1 --directory web-client` from the repository root. Open [the local page](http://127.0.0.1:4289/). Serve the files from the root path when hosting elsewhere. Run `node --test web-client/providers.test.mjs` to test the transport.

## Connections

- Browser AI uses an installed [Prompt API](https://developer.chrome.com/docs/ai/prompt-api) model if the browser supports it.
- For [Ollama](https://docs.ollama.com/openai), choose a downloaded model name. The client expects the local chat completions endpoint on port 11434. Keep the service on loopback and permit only the exact trusted site origin in OLLAMA_ORIGINS. Disable cloud features to keep inference local. Check your browser's local network permissions.
- For a compatible endpoint, supply its full HTTPS URL ending in /chat/completions, a model ID, and an optional restricted key. The provider must permit browser access from your origin. Providers may retain text or charge for use. Check their terms. Prefer the local option for private information. No proxy fallback is provided.
- The hosted site also offers a private internal operator connection. It is disabled on independent installations. You do not need an account on the operator's server to use your own AI.

Connection credentials live in tab memory. Refresh to discard them. Switches reset chat history. The client sends only recent turns, shows replies as plain text and can export the conversation to a local text file. A provider can continue working after Stop. Verify important details.
