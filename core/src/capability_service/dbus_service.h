#pragma once

#include "capability_registry.h"\n#include "telephony_probe.h"

#include <QCoreApplication>
#include <QDBusAbstractAdaptor>
#include <QDBusConnection>
#include <QObject>

namespace supy {

class CapabilityDbusAdaptor final : public QDBusAbstractAdaptor {
    Q_OBJECT
    Q_CLASSINFO("D-Bus Interface", "org.supy.Core1")

public:
    explicit CapabilityDbusAdaptor(CapabilityRegistry* registry,
                                   QObject* parent = nullptr);

public slots:
    QString GetVersion() const;
    QString GetSnapshotJson() const;
    QString GetCapabilityState(uint capabilityId) const;\n    QString GetTelephonySnapshotJson() const;

private:
    CapabilityRegistry* registry_;\n    TelephonyProbe telephonyProbe_;
};

bool registerCapabilityService(QCoreApplication& app,
                               CapabilityRegistry& registry,
                               QString* errorMessage);

} // namespace supy
