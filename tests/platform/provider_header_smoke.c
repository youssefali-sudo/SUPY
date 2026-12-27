#include "supy/platform/provider_v1.h"

int main(void) {
    supy_board_identity_v1 identity = {0};
    supy_capability_v1 capability = {0};

    identity.struct_size = (uint32_t)sizeof(identity);
    capability.struct_size = (uint32_t)sizeof(capability);
    capability.capability_id = SUPY_CAP_DISPLAY;
    capability.state = SUPY_CAPABILITY_UNKNOWN;

    return (int)(identity.struct_size == 0u || capability.struct_size == 0u);
}
