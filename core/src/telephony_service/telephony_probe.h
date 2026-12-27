#pragma once

#include <QJsonObject>
#include <QString>
#include <QStringList>
#include <QVariantMap>

namespace supy {

struct TelephonyModemSnapshot {
    QString objectPath;
    QString manufacturer;
    QString model;
    QString operatorName;
    bool powered = false;
    bool online = false;
    bool voiceCalls = false;
    bool sms = false;
    bool simManager = false;
    bool simPresent = false;
    bool networkRegistration = false;
    bool roaming = false;
    QString registrationStatus = QStringLiteral("unknown");
    int signalStrength = -1;

    static TelephonyModemSnapshot fromProperties(
        const QString& objectPath,
        const QVariantMap& properties,
        const QVariantMap& registrationProperties = {},
        const QVariantMap& simProperties = {});
    QJsonObject toJson() const;
};

class TelephonyProbe final {
public:
    QJsonObject snapshot() const;
    static QJsonObject snapshotFromModems(
        const QList<TelephonyModemSnapshot>& modems,
        bool backendAvailable,
        const QString& backendError = {});
};

} // namespace supy
