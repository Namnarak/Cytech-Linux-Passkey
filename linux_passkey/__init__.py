"""Linux Passkey: a software FIDO2 / WebAuthn authenticator for Linux."""

__version__ = "1.1.0"

APP_ID = "dev.cytechteam.Passkey"
# The app itself owns APP_ID on the session bus (GApplication), so the
# daemon uses its own name.
DBUS_NAME = APP_ID + ".Daemon"
DBUS_PATH = "/dev/cytechteam/Passkey/Daemon"
DBUS_INTERFACE = "dev.cytechteam.Passkey1"
