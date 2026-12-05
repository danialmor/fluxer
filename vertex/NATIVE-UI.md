# VERTEX Messenger 2.0 — native client development

This branch retains Fluxer's original React client, routes, settings, message composer, channels, guilds and call components. Only the source palette is adjusted: soft navy dark/coal surfaces, saturated blue default accent, existing semantic status families. Light surfaces remain unchanged. Runtime branding uses vertex-brand.json and rexctl; an instance accent may override the default blue.

Build on a Docker host with `make image IMAGE=vertex-messenger:2.0-dev` following upstream build instructions. This is untested development source. Use a separate test instance and volume. The official container does not contain these modifications; use the custom image after testing. Verify native login, messages, channels, calls and light/dark/mobile views before configuring the VERTEX endpoint. Do not overwrite existing data or publish credentials.

Previous simulator is preserved in VERTEX branch archive/messenger-v1.3.0. Native client is not deployed yet.
