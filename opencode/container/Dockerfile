# Per-user OpenCode sandbox image (Cloudflare Containers / any OCI runtime)
# Upstream: anomalyco/opencode, MIT. One container per user, never multiplexed.
FROM ghcr.io/anomalyco/opencode:latest
# Persistent mounts (provisioner must attach per-user volume/snapshot):
#   /root/.local/share/opencode  (sessions DB)
#   /root/.config/opencode       (config; provider keys injected by Worker proxy, not baked in)
#   /workspace                   (user code; Git is source of truth, R2 backup on sleep)
ENV OPENCODE_HOST=0.0.0.0 OPENCODE_PORT=4096
EXPOSE 4096
# OPENCODE_PASSWORD is generated per user server-side and injected at runtime;
# the browser never sees it — the ADAPT2US Worker proxies after auth+entitlement.
ENTRYPOINT ["opencode","serve","--hostname","0.0.0.0","--port","4096"]
