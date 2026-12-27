#include "capability_registry.h"

#include <QFile>
#include <QJsonArray>
#include <QSysInfo>
#include <sys/utsname.h>

namespace supy {
namespace {

QString readBoardModel()
{
    // Device-tree model is descriptive metadata only. It is never treated as
    // proof that a device capability or a SUPY board port is supported.
    const QStringList candidates = {
        QStringLiteral("/proc/device-tree/model"),
        QStringLiteral("/sys/firmware/devicetree/base/model")
    };

    for (const QString& path : candidates) {
        QFile file(path);
        if (!file.open(QIODevice::ReadOnly))
            continue;

        QByteArray value = file.read(257);
        if (value.size() > 256)
            continue;

        while (!value.isEmpty() && value.endsWith('\0'))
            value.chop(1);

        const QString model = QString::fromUtf8(value).trimmed();
        if (!model.isEmpty() && !model.contains(QChar::ReplacementCharacter))
            return model;
    }

    return QStringLiteral("unknown");
}

} // namespace

CapabilityRegistry::CapabilityRegistry()
    : boardModel_(readBoardModel()),
      architecture_(QSysInfo::currentCpuArchitecture()),
      kernelRelease_(QString::fromLocal8Bit(QSysInfo::kernelVersion()))
{
    // Until a reviewed board provider supplies evidence, every hardware
    // capability remains UNKNOWN. Never infer hardware support from a model.
    capabilities_ = {
        {1, QStringLiteral("display"), CapabilityState::Unknown},
        {2, QStringLiteral("touch"), CapabilityState::Unknown},
        {3, QStringLiteral("audio_output"), CapabilityState::Unknown},
        {4, QStringLiteral("audio_input"), CapabilityState::Unknown},
        {5, QStringLiteral("wifi"), CapabilityState::Unknown},
        {6, QStringLiteral("bluetooth"), CapabilityState::Unknown},
        {7, QStringLiteral("cellular"), CapabilityState::Unknown},
        {8, QStringLiteral("camera"), CapabilityState::Unknown},
        {9, QStringLiteral("gnss"), CapabilityState::Unknown},
        {10, QStringLiteral("sensors"), CapabilityState::Unknown},
        {11, QStringLiteral("battery"), CapabilityState::Unknown},
        {12, QStringLiteral("suspend_resume"), CapabilityState::Unknown},
        {13, QStringLiteral("storage"), CapabilityState::Unknown},
        {14, QStringLiteral("usb"), CapabilityState::Unknown}
    };
}

QString CapabilityRegistry::boardModel() const { return boardModel_; }
QString CapabilityRegistry::architecture() const { return architecture_; }
QString CapabilityRegistry::kernelRelease() const { return kernelRelease_; }
const QVector<Capability>& CapabilityRegistry::capabilities() const noexcept
{
    return capabilities_;
}

CapabilityState CapabilityRegistry::stateFor(std::uint32_t id) const noexcept
{
    for (const Capability& capability : capabilities_) {
        if (capability.id == id)
            return capability.state;
    }
    return CapabilityState::Unknown;
}

QString stateName(CapabilityState state)
{
    switch (state) {
    case CapabilityState::Unavailable: return QStringLiteral("unavailable");
    case CapabilityState::Available: return QStringLiteral("available");
    case CapabilityState::Degraded: return QStringLiteral("degraded");
    case CapabilityState::Unknown:
    default: return QStringLiteral("unknown");
    }
}

QJsonObject CapabilityRegistry::snapshot() const
{
    QJsonArray items;
    for (const Capability& capability : capabilities_) {
        QJsonObject item;
        item.insert(QStringLiteral("id"), static_cast<int>(capability.id));
        item.insert(QStringLiteral("name"), capability.name);
        item.insert(QStringLiteral("state"), stateName(capability.state));
        items.append(item);
    }

    QJsonObject board;
    board.insert(QStringLiteral("model"), boardModel_);
    board.insert(QStringLiteral("architecture"), architecture_);
    board.insert(QStringLiteral("kernel_release"), kernelRelease_);

    QJsonObject result;
    result.insert(QStringLiteral("contract_version"), 1);
    result.insert(QStringLiteral("provider_loaded"), false);
    result.insert(QStringLiteral("board"), board);
    result.insert(QStringLiteral("capabilities"), items);
    return result;
}

} // namespace supy
