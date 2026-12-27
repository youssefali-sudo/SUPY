#include "capability_registry.h"
#include "dbus_service.h"

#include <QCoreApplication>
#include <QDebug>

int main(int argc, char* argv[])
{
    QCoreApplication app(argc, argv);
    QCoreApplication::setApplicationName(QStringLiteral("supy-capability-service"));
    QCoreApplication::setApplicationVersion(QStringLiteral("0.1.0"));

    supy::CapabilityRegistry registry;
    QString error;
    if (!supy::registerCapabilityService(app, registry, &error)) {
        qCritical().noquote() << "SUPY capability service failed:" << error;
        return 1;
    }

    qInfo() << "SUPY capability service is ready on the system D-Bus";
    return app.exec();
}
