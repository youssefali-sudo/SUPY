# SUPY Notes

A first-party Qt Quick/QML local notes application. It supports creating,
editing, listing and deleting notes in a SQLite database managed by
Qt LocalStorage.

## Privacy
- Notes remain in the app-local database in this prototype.
- No account, network, analytics, microphone, camera or location permission.
- This prototype does not claim application-level encryption at rest.
- Deletion removes the row; it is not a secure-erasure guarantee.

## Release status
QML source only. It is not yet packaged as an Ubuntu Touch Click package and
has not been run on a physical device.
