cmake_minimum_required(VERSION 3.16)
project(supy_core_capability_service VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_AUTOMOC ON)

find_package(Qt5 5.12 REQUIRED COMPONENTS Core DBus)

add_library(supy-capability-registry
    src/capability_service/capability_registry.cpp
    src/capability_service/capability_registry.h
)
target_link_libraries(supy-capability-registry PUBLIC Qt5::Core)
target_include_directories(supy-capability-registry PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/src/capability_service
)
target_compile_options(supy-capability-registry PRIVATE
    -Wall -Wextra -Wpedantic -Werror
)

add_library(supy-telephony-probe
    src/telephony_service/telephony_probe.cpp
    src/telephony_service/telephony_probe.h
)
target_link_libraries(supy-telephony-probe PUBLIC Qt5::Core Qt5::DBus)
target_include_directories(supy-telephony-probe PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/src/telephony_service
)
target_compile_options(supy-telephony-probe PRIVATE
    -Wall -Wextra -Wpedantic -Werror
)

add_executable(supy-capability-service
    src/capability_service/main.cpp
    src/capability_service/dbus_service.cpp
    src/capability_service/dbus_service.h
)
target_link_libraries(supy-capability-service PRIVATE
    supy-capability-registry supy-telephony-probe Qt5::Core Qt5::DBus
)
target_compile_options(supy-capability-service PRIVATE
    -Wall -Wextra -Wpedantic -Werror
)

include(CTest)
if(BUILD_TESTING)
    add_executable(supy-capability-registry-test
        ../tests/platform/capability_registry_test.cpp
    )
    target_link_libraries(supy-capability-registry-test PRIVATE
        supy-capability-registry Qt5::Core
    )
    target_compile_options(supy-capability-registry-test PRIVATE
        -Wall -Wextra -Wpedantic -Werror
    )
    add_test(NAME capability-registry-contract
             COMMAND supy-capability-registry-test)

    add_executable(supy-telephony-probe-test
        ../tests/platform/telephony_probe_test.cpp
    )
    target_link_libraries(supy-telephony-probe-test PRIVATE
        supy-telephony-probe Qt5::Core Qt5::DBus
    )
    target_compile_options(supy-telephony-probe-test PRIVATE
        -Wall -Wextra -Wpedantic -Werror
    )
    add_test(NAME telephony-probe-contract
             COMMAND supy-telephony-probe-test)
endif()

install(TARGETS supy-capability-service
        RUNTIME DESTINATION bin)
install(FILES
        ${CMAKE_CURRENT_SOURCE_DIR}/../packaging/dbus/org.supy.Core1.conf
        DESTINATION share/dbus-1/system.d)
install(FILES
        ${CMAKE_CURRENT_SOURCE_DIR}/../packaging/dbus/org.supy.Core1.service
        DESTINATION share/dbus-1/system-services)
install(FILES
        ${CMAKE_CURRENT_SOURCE_DIR}/../packaging/systemd/supy-capability-service.service
        DESTINATION lib/systemd/system)
