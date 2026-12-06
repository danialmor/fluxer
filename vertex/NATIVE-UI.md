# VERTEX Messenger — stock Fluxer interface

Owner decision: preserve the original Fluxer UI, palette, layout, menus and functionality. No custom UI or palette changes. Only the instance name and supported logo assets are set through the native runtime branding mechanism. The official release container can be used without compiling a custom client. This does not change all upstream legal attribution or desktop package identifiers.

Deploy the official pinned release using vertex/deploy/prepare.py and the operator guide; configure a fresh test instance, apply vertex/branding/apply.py, verify sign-in, channels, messages, permissions, calls and file transfer. No live instance is connected yet. Preserve previous simulator in VERTEX archive/messenger-v1.3.0. Do not claim production readiness until tested.
