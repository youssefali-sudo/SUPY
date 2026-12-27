#include "dbus_service.h"

#include <QCoreApplication>
#include <QDBusConnectionInterface>
#include <QDBusError>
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

QString CapabilityDbusAdaptor::GetSnapshotJson() const
{
    return QString::fromUtf8(
        QJsonDocument(registry_->snapshot()).toJson(QJsonDocument::Compact));
}

QString CapabilityDbusAdaptor::GetCapabilityState(uint capabilityId) const
{
    return stateName(registry_->stateFor(capabilityId));
}

QString CapabilityDbusAdaptor::GetTelephonySnapshotJson() const\n{\n    return QString::fromUtf8(\n        QJsonDocument(telephonyProbe_.snapshot()).toJson(QJsonDocument::Compact));\n}\n\nbool registerCapabilityService(QCoreApplication& app,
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
