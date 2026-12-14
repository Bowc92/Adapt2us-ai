# Current implementation
Local Lemonade OpenAI-compatible chat adapter with bounded inputs, mockable transport, no redirects, no tool execution and no paid fallback. The loopback endpoint is a development assumption; verify the installed Lemonade version/configuration before actual inference. No GUI, persistence or hosted auth yet.

Tests written but execution not yet verified. Python 3.10+, no mandatory third-party dependencies. Run `python -m unittest discover -s tests -v`. Use synthetic data only. No production deployment, live integrations or paid resources.
