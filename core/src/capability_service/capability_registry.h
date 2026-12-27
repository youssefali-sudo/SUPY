#pragma once

#include <QJsonObject>
#include <QString>
#include <QVector>
#include <cstdint>

namespace supy {

enum class CapabilityState : std::uint32_t {
    Unknown = 0,
    Unavailable = 1,
    Available = 2,
    Degraded = 3
};

struct Capability {
    std::uint32_t id;
    QString name;
    CapabilityState state;
};

class CapabilityRegistry final {
public:
    CapabilityRegistry();

    QString boardModel() const;
    QString architecture() const;
    QString kernelRelease() const;
    const QVector<Capability>& capabilities() const noexcept;
    CapabilityState stateFor(std::uint32_t id) const noexcept;
    QJsonObject snapshot() const;

private:
    QString boardModel_;
    QString architecture_;
    QString kernelRelease_;
    QVector<Capability> capabilities_;
};

QString stateName(CapabilityState state);

} // namespace supy
