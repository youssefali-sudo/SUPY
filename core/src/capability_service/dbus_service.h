#pragma once

#include "capability_registry.h"
#include "telephony_probe.h"

#include <QCoreApplication>
#include <QDBusAbstractAdaptor>
#include <QDBusConnection>
#include <QDBusContext>
#include <QObject>

namespace supy {

class CapabilityDbusAdaptor final : public QDBusAbstractAdaptor, protected QDBusContext {
    Q_OBJECT
    Q_CLASSINFO("D-Bus Interface", "org.supy.Core1")

public:
    explicit CapabilityDbusAdaptor(CapabilityRegistry* registry,
                                   QObject* parent = nullptr);

public slots:
    QString GetVersion() const;
    QString GetPeerIdentityJson() const;
    QString GetSnapshotJson() const;
    QString GetCapabilityState(uint capabilityId) const;
    QString GetTelephonySnapshotJson() const;

private:
    CapabilityRegistry* registry_;
    TelephonyProbe telephonyProbe_;
};

bool registerCapabilityService(QCoreApplication& app,
                               CapabilityRegistry& registry,
                               QString* errorMessage);

} // namespace supy
