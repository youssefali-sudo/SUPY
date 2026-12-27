#include "capability_registry.h"

#include <cstdlib>
#include <iostream>

int main()
{
    const supy::CapabilityRegistry registry;
    const auto& capabilities = registry.capabilities();

    if (capabilities.size() != 14) {
        std::cerr << "Expected 14 capability entries\n";
        return EXIT_FAILURE;
    }

    for (const auto& capability : capabilities) {
        if (capability.state != supy::CapabilityState::Unknown) {
            std::cerr << "Capabilities must default to unknown\n";
            return EXIT_FAILURE;
        }
    }

    if (registry.stateFor(9999) != supy::CapabilityState::Unknown) {
        std::cerr << "Unknown capability IDs must fail closed\n";
        return EXIT_FAILURE;
    }

    const auto snapshot = registry.snapshot();
    if (snapshot.value(QStringLiteral("contract_version")).toInt() != 1 ||
        snapshot.value(QStringLiteral("provider_loaded")).toBool()) {
        std::cerr << "Snapshot contract metadata is incorrect\n";
        return EXIT_FAILURE;
    }

    if (supy::stateName(supy::CapabilityState::Available) !=
        QStringLiteral("available")) {
        std::cerr << "Capability state mapping is incorrect\n";
        return EXIT_FAILURE;
    }

    std::cout << "Capability registry contract checks passed\n";
    return EXIT_SUCCESS;
}
