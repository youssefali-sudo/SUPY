#include "dbus_service.h"

#include <QCoreApplication>
#include <QDBusConnectionInterface>
#include <QDBusError>
#include <QDBusReply>
#include <QJsonObject>
#include <QJsonDocument>

namespace supy {
namespace {
constexpr auto kServiceName = "org.supy.Core1";
constexpr auto kObjectPath = "/org/supy/Core1";
}

CapabilityDbusAdaptor::CapabilityDbusAdaptor(CapabilityRegistry* registry,
                                             QObject* parent)
    : QDBusAbstractAdaptor(parent), registry_(registry)
{
}

QString CapabilityDbusAdaptor::GetVersion() const
{
    return QStringLiteral("1");
}

QString CapabilityDbusAdaptor::GetPeerIdentityJson() const
{
    QJsonObject identity;
    identity.insert(QStringLiteral("schema_version"), 1);
    identity.insert(QStringLiteral("authenticated_peer"), false);

    if (!calledFromDBus()) {
        identity.insert(QStringLiteral("reason"), QStringLiteral("not_called_over_dbus"));
        return QString::fromUtf8(QJsonDocument(identity).toJson(QJsonDocument::Compact));
    }

    const QString sender = message().service();
    if (!sender.startsWith(QStringLiteral(":"))) {
        identity.insert(QStringLiteral("reason"), QStringLiteral("invalid_dbus_sender"));
        return QString::fromUtf8(QJsonDocument(identity).toJson(QJsonDocument::Compact));
    }

    if (!connection().interface()) {
        identity.insert(QStringLiteral("reason"), QStringLiteral("bus_identity_unavailable"));
        return QString::fromUtf8(QJsonDocument(identity).toJson(QJsonDocument::Compact));
    }

    const QDBusReply<uint> uidReply = connection().interface()->serviceUid(sender);
    if (!uidReply.isValid()) {
        identity.insert(QStringLiteral("reason"), QStringLiteral("peer_uid_lookup_failed"));
        return QString::fromUtf8(QJsonDocument(identity).toJson(QJsonDocument::Compact));
    }

    identity.insert(QStringLiteral("authenticated_peer"), true);
    identity.insert(QStringLiteral("sender_unique_name"), sender);
    identity.insert(QStringLiteral("unix_uid"), static_cast<int>(uidReply.value()));
    identity.insert(QStringLiteral("identity_source"), QStringLiteral("system_dbus_credentials"));
    return QString::fromUtf8(QJsonDocument(identity).toJson(QJsonDocument::Compact));
}

QString CapabilityDbusAdaptor::GetSnapshotJson() const
{
    return QString::fromUtf8(
        QJsonDocument(registry_->snapshot()).toJson(QJsonDocument::Compact));
}

QString CapabilityDbusAdaptor::GetCapabilityState(uint capabilityId) const
{
    return stateName(registry_->stateFor(capabilityId));
}

QString CapabilityDbusAdaptor::GetTelephonySnapshotJson() const
{
    return QString::fromUtf8(
        QJsonDocument(telephonyProbe_.snapshot()).toJson(QJsonDocument::Compact));
}

bool registerCapabilityService(QCoreApplication& app,
                               CapabilityRegistry& registry,
                               QString* errorMessage)
{
    Q_UNUSED(app);

    QDBusConnection bus = QDBusConnection::systemBus();
    if (!bus.isConnected()) {
        if (errorMessage)
            *errorMessage = QStringLiteral("Cannot connect to the system D-Bus");
        return false;
    }

    if (!bus.registerService(QString::fromLatin1(kServiceName))) {
        if (errorMessage)
            *errorMessage = bus.lastError().message();
        return false;
    }

    auto* object = new QObject(&app);
    new CapabilityDbusAdaptor(&registry, object);

    if (!bus.registerObject(QString::fromLatin1(kObjectPath), object,
                            QDBusConnection::ExportAdaptors)) {
        if (errorMessage)
            *errorMessage = bus.lastError().message();
        bus.unregisterService(QString::fromLatin1(kServiceName));
        object->deleteLater();
        return false;
    }

    return true;
}

} // namespace supy
