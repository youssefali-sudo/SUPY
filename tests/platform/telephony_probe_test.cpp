#include "telephony_probe.h"

#include <QJsonArray>
#include <QJsonDocument>
#include <cstdlib>
#include <iostream>

int main()
{
    QVariantMap properties;
    properties.insert(QStringLiteral("Manufacturer"), QStringLiteral("Test Modem"));
    properties.insert(QStringLiteral("Model"), QStringLiteral("Reference"));
    properties.insert(QStringLiteral("Powered"), true);
    properties.insert(QStringLiteral("Online"), true);
    properties.insert(QStringLiteral("Serial"), QStringLiteral("MUST_NOT_LEAK"));
    properties.insert(QStringLiteral("Interfaces"), QStringList{
        QStringLiteral("org.ofono.VoiceCallManager"),
        QStringLiteral("org.ofono.MessageManager"),
        QStringLiteral("org.ofono.SimManager"),
        QStringLiteral("org.ofono.NetworkRegistration")
    });

    QVariantMap registration;
    registration.insert(QStringLiteral("Status"), QStringLiteral("roaming"));
    registration.insert(QStringLiteral("Name"), QStringLiteral("Example Carrier"));
    registration.insert(QStringLiteral("Strength"), 73);
    registration.insert(QStringLiteral("CellId"), QStringLiteral("PRIVATE_CELL_ID"));

    QVariantMap sim;
    sim.insert(QStringLiteral("Present"), true);
    sim.insert(QStringLiteral("SubscriberIdentity"), QStringLiteral("PRIVATE_IMSI"));

    const auto modem = supy::TelephonyModemSnapshot::fromProperties(
        QStringLiteral("/ril_0"), properties, registration, sim);
    if (!modem.voiceCalls || !modem.sms || !modem.simManager ||
        !modem.simPresent || !modem.networkRegistration || !modem.roaming ||
        modem.operatorName != QStringLiteral("Example Carrier") ||
        modem.signalStrength != 73 ||
        modem.registrationStatus != QStringLiteral("roaming")) {
        std::cerr << "Telephony capability parsing failed" << std::endl;
        return EXIT_FAILURE;
    }

    const auto snapshot = supy::TelephonyProbe::snapshotFromModems({modem}, true);
    const QJsonArray modems = snapshot.value(QStringLiteral("modems")).toArray();
    const QByteArray json = QJsonDocument(snapshot).toJson(QJsonDocument::Compact);
    if (modems.size() != 1 ||
        !snapshot.value(QStringLiteral("voice_calls_available")).toBool() ||
        !snapshot.value(QStringLiteral("sms_available")).toBool() ||
        !modems.first().toObject().value(QStringLiteral("sim_present")).toBool() ||
        !modems.first().toObject().value(QStringLiteral("roaming")).toBool() ||
        json.contains("MUST_NOT_LEAK") || json.contains("Serial") ||
        json.contains("PRIVATE_IMSI") || json.contains("PRIVATE_CELL_ID") ||
        json.contains("SubscriberIdentity") || json.contains("CellId")) {
        std::cerr << "Telephony snapshot contract or privacy check failed" << std::endl;
        return EXIT_FAILURE;
    }

    const auto unavailable = supy::TelephonyProbe::snapshotFromModems(
        {}, false, QStringLiteral("ofono_unavailable"));
    if (unavailable.value(QStringLiteral("backend_available")).toBool() ||
        unavailable.value(QStringLiteral("modem_count")).toInt() != 0) {
        std::cerr << "Unavailable backend must fail closed" << std::endl;
        return EXIT_FAILURE;
    }

    std::cout << "Telephony probe contract checks passed" << std::endl;
    return EXIT_SUCCESS;
}
