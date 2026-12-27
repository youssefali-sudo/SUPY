#ifndef SUPY_PLATFORM_PROVIDER_V1_H
#define SUPY_PLATFORM_PROVIDER_V1_H

/*
 * SUPY OS board-provider ABI v1
 *
 * Narrow, read-only discovery contract between SUPY Core and a board-specific
 * provider. This is not a hardware driver API and grants no permission to
 * perform privileged operations.
 *
 * Privileged actions remain behind trusted Ubuntu Touch / Linux services,
 * their authorization checks, and the platform security policy.
 */

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define SUPY_PLATFORM_ABI_V1 1u
#define SUPY_PLATFORM_ID_MAX 64u
#define SUPY_PLATFORM_NAME_MAX 96u
#define SUPY_PLATFORM_VERSION_MAX 48u

typedef enum supy_capability_state_v1 {
    SUPY_CAPABILITY_UNKNOWN = 0,
    SUPY_CAPABILITY_UNAVAILABLE = 1,
    SUPY_CAPABILITY_AVAILABLE = 2,
    SUPY_CAPABILITY_DEGRADED = 3
} supy_capability_state_v1;

typedef enum supy_capability_id_v1 {
    SUPY_CAP_DISPLAY = 1,
    SUPY_CAP_TOUCH = 2,
    SUPY_CAP_AUDIO_OUTPUT = 3,
    SUPY_CAP_AUDIO_INPUT = 4,
    SUPY_CAP_WIFI = 5,
    SUPY_CAP_BLUETOOTH = 6,
    SUPY_CAP_CELLULAR = 7,
    SUPY_CAP_CAMERA = 8,
    SUPY_CAP_GNSS = 9,
    SUPY_CAP_SENSORS = 10,
    SUPY_CAP_BATTERY = 11,
    SUPY_CAP_SUSPEND_RESUME = 12,
    SUPY_CAP_STORAGE = 13,
    SUPY_CAP_USB = 14
} supy_capability_id_v1;

typedef struct supy_board_identity_v1 {
    uint32_t struct_size;
    char board_id[SUPY_PLATFORM_ID_MAX];
    char vendor[SUPY_PLATFORM_NAME_MAX];
    char model[SUPY_PLATFORM_NAME_MAX];
    char architecture[SUPY_PLATFORM_VERSION_MAX];
    char kernel_release[SUPY_PLATFORM_VERSION_MAX];
} supy_board_identity_v1;

typedef struct supy_capability_v1 {
    uint32_t struct_size;
    uint32_t capability_id;
    supy_capability_state_v1 state;
    uint32_t flags;
} supy_capability_v1;

/* Provider callbacks must be deterministic, bounded, and read-only.
 * Return 0 on success; a negative value indicates an error.
 */
typedef struct supy_platform_provider_v1 {
    uint32_t abi_version;
    uint32_t struct_size;
    int32_t (*get_board_identity)(supy_board_identity_v1 *out_identity);
    int32_t (*get_capability)(
        uint32_t capability_id,
        supy_capability_v1 *out_capability
    );
} supy_platform_provider_v1;

/* A board provider exports this symbol. */
const supy_platform_provider_v1 *supy_platform_provider_get_v1(void);

#ifdef __cplusplus
}
#endif

#endif
