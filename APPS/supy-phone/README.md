# SUPY Phone

Arabic-first Qt Quick interface for cellular calls and SMS composition.

## Current implementation

- Validates a dialable phone-number shape before handing it to the platform.
- Opens the system call handler with a `tel:` URI.
- Opens the system messaging handler with an `sms:` URI and a prefilled body.
- The user reviews the recipient and explicitly confirms the call or message in
  the trusted platform application.
- The app does not read SMS inboxes, contacts, call history, SIM identifiers,
  IMSI, IMEI, or modem serial numbers.
- It does not send SMS or initiate a call directly from a background process.

## Platform dependencies

The URI handlers must be registered by the target Ubuntu Touch/Lomiri image.
The modem backend must expose the corresponding call and message interfaces.
SUPY Core separately probes oFono capabilities and reports only modem metadata
needed for capability status.

## Release status

Source prototype only. The QML screen and URI handoff have not yet been
validated on a physical device or a packaged Ubuntu Touch image. Dual-SIM,
VoLTE/IMS, emergency calling, carrier-specific behavior, and audio routing
remain device-port validation requirements.

## Security and platform contract

The manifest permissions are declarations only at this stage; the SUPY app
registry does not yet enforce runtime permissions. The QML screen delegates
to registered `tel:` and `sms:` handlers, so the trusted system app remains
responsible for final confirmation. The Core probe is read-only and does not
initiate calls, send messages, or change radio state.
