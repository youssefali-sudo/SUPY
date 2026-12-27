#include "telephony_probe.h"

#include <QDBusArgument>
#include <QDBusConnection>
#include <QDBusMessage>
#include <QJsonArray>
#include <QDBusObjectPath>
#include <QVariant>

namespace supy {
namespace {
constexpr auto kOfonoService = "org.ofono";
constexpr auto kOfonoRoot = "/";
constexpr auto kManagerInterface = "org.ofono.Manager";
constexpr auto kVoiceInterface = "org.ofono.VoiceCallManager";
constexpr auto kMessageInterface = "org.ofono.MessageManager";
constexpr auto kSimInterface = "org.ofono.SimManager";
constexpr auto kNetworkInterface = "org.ofono.NetworkRegistration";

bool hasInterface(const QStringList& interfaces, const QString& name)
{
    return interfaces.contains(name);
}

QVariantMap readInterfaceProperties(const QDBusConnection& bus,
                                    const QString& path,
                                    const QString& interfaceName)
{
    const QDBusMessage call = QDBusMessage::createMethodCall(
        QString::fromLatin1(kOfonoService), path, interfaceName,
        QStringLiteral("GetProperties"));
    const QDBusMessage reply = bus.call(call, QDBus::Block, 2000);
    if (reply.type() != QDBusMessage::ReplyMessage || reply.arguments().isEmpty())
        return {};
    return reply.arguments().first().toMap();
}
} // namespace

TelephonyModemSnapshot TelephonyModemSnapshot::fromProperties(
    const QString& objectPath,
    const QVariantMap& properties,
    const QVariantMap& registrationProperties,
    const QVariantMap& simProperties)
{
    TelephonyModemSnapshot result;
    result.objectPath = objectPath;
    result.manufacturer = properties.value(QStringLiteral("Manufacturer")).toString();
    result.model = properties.value(QStringLiteral("Model")).toString();
    result.powered = properties.value(QStringLiteral("Powered")).toBool();
    result.online = properties.value(QStringLiteral("Online")).toBool();

    const QStringList interfaces = properties.value(QStringLiteral("Interfaces")).toStringList();
    result.voiceCalls = hasInterface(interfaces, QString::fromLatin1(kVoiceInterface));
    result.sms = hasInterface(interfaces, QString::fromLatin1(kMessageInterface));
    result.simManager = hasInterface(interfaces, QString::fromLatin1(kSimInterface));
    result.networkRegistration = hasInterface(interfaces, QString::fromLatin1(kNetworkInterface));

    if (result.simManager)
        result.simPresent = simProperties.value(QStringLiteral("Present")).toBool();

    if (result.networkRegistration) {
        result.registrationStatus =
            registrationProperties.value(QStringLiteral("Status")).toString();
        if (result.registrationStatus.isEmpty())
            result.registrationStatus = QStringLiteral("unknown");
        result.operatorName =
            registrationProperties.value(QStringLiteral("Name")).toString();
        result.roaming = result.registrationStatus.compare(
            QStringLiteral("roaming"), Qt::CaseInsensitive) == 0;

        bool strengthOk = false;
        const int strength =
            registrationProperties.value(QStringLiteral("Strength")).toInt(&strengthOk);
        if (strengthOk && strength >= 0 && strength <= 100)
            result.signalStrength = strength;
    }
    return result;
}

QJsonObject TelephonyModemSnapshot::toJson() const
{
    QJsonObject result;
    result.insert(QStringLiteral("object_path"), objectPath);
    result.insert(QStringLiteral("manufacturer"), manufacturer);
    result.insert(QStringLiteral("model"), model);
    result.insert(QStringLiteral("powered"), powered);
    result.insert(QStringLiteral("online"), online);
    result.insert(QStringLiteral("radio_state"),
                  !powered ? QStringLiteral("powered_off")
                           : (online ? QStringLiteral("online") : QStringLiteral("offline")));
    result.insert(QStringLiteral("voice_calls_supported"), voiceCalls);
    result.insert(QStringLiteral("sms_supported"), sms);
    result.insert(QStringLiteral("sim_manager_available"), simManager);
    result.insert(QStringLiteral("sim_present"), simManager ? QJsonValue(simPresent)
                                                            : QJsonValue(QJsonValue::Null));
    result.insert(QStringLiteral("network_registration_available"), networkRegistration);
    result.insert(QStringLiteral("operator_name"), operatorName);
    result.insert(QStringLiteral("registration_status"), registrationStatus);
    result.insert(QStringLiteral("roaming"), roaming);
    result.insert(QStringLiteral("signal_strength_percent"), signalStrength);
    return result;
}

QJsonObject TelephonyProbe::snapshotFromModems(
    const QList<TelephonyModemSnapshot>& modems,
    bool backendAvailable,
    const QString& backendError)
{
    QJsonArray modemArray;
    bool voice = false;
    bool sms = false;
    bool sim = false;
    bool registration = false;
    for (const auto& modem : modems) {
        modemArray.append(modem.toJson());
        voice = voice || modem.voiceCalls;
        sms = sms || modem.sms;
        sim = sim || modem.simManager;
        registration = registration || modem.networkRegistration;
    }

    QJsonObject result;
    result.insert(QStringLiteral("backend"), QStringLiteral("oFono"));
    result.insert(QStringLiteral("backend_available"), backendAvailable);
    result.insert(QStringLiteral("modem_count"), modemArray.size());
    result.insert(QStringLiteral("voice_calls_available"), voice);
    result.insert(QStringLiteral("sms_available"), sms);
    result.insert(QStringLiteral("sim_management_available"), sim);
    result.insert(QStringLiteral("network_registration_available"), registration);
    result.insert(QStringLiteral("modems"), modemArray);
    if (!backendError.isEmpty())
        result.insert(QStringLiteral("backend_error"), backendError);
    result.insert(QStringLiteral("privacy"),
                  QStringLiteral("No phone numbers, IMSI, IMEI, SIM identifiers, or message contents are collected."));
    return result;
}

QJsonObject TelephonyProbe::snapshot() const
{
    const QDBusConnection bus = QDBusConnection::systemBus();
    if (!bus.isConnected())
        return snapshotFromModems({}, false, QStringLiteral("system_dbus_unavailable"));

    const QDBusMessage call = QDBusMessage::createMethodCall(
        QString::fromLatin1(kOfonoService), QString::fromLatin1(kOfonoRoot),
        QString::fromLatin1(kManagerInterface), QStringLiteral("GetModems"));
    const QDBusMessage reply = bus.call(call, QDBus::Block, 3000);
    if (reply.type() != QDBusMessage::ReplyMessage || reply.arguments().isEmpty())
        return snapshotFromModems({}, false,
                                   QStringLiteral("ofono_unavailable_or_access_denied"));

    const QDBusArgument array = reply.arguments().first().value<QDBusArgument>();
    if (array.currentType() != QDBusArgument::ArrayType)
        return snapshotFromModems({}, false, QStringLiteral("invalid_ofono_reply"));

    QList<TelephonyModemSnapshot> modems;
    QDBusArgument iterator = array;
    iterator.beginArray();
    while (!iterator.atEnd()) {
        QDBusObjectPath objectPath;
        QVariantMap properties;
        iterator.beginStructure();
        iterator >> objectPath >> properties;
        iterator.endStructure();

        const QString path = objectPath.path();
        const QStringList interfaces =
            properties.value(QStringLiteral("Interfaces")).toStringList();
        QVariantMap registrationProperties;
        QVariantMap simProperties;
        if (hasInterface(interfaces, QString::fromLatin1(kNetworkInterface)))
            registrationProperties = readInterfaceProperties(
                bus, path, QString::fromLatin1(kNetworkInterface));
        if (hasInterface(interfaces, QString::fromLatin1(kSimInterface)))
            simProperties = readInterfaceProperties(
                bus, path, QString::fromLatin1(kSimInterface));

        modems.append(TelephonyModemSnapshot::fromProperties(
            path, properties, registrationProperties, simProperties));
    }
    iterator.endArray();
    return snapshotFromModems(modems, true);
}

} // namespace supy
