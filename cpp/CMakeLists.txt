cmake_minimum_required(VERSION 3.15)
project(ClassTopSDK VERSION 1.0.0 LANGUAGES CXX)

# Set C++ standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Options
option(CLASSTOP_SDK_BUILD_EXAMPLES "Build example plugins" ON)
option(CLASSTOP_SDK_BUILD_TESTS "Build tests" OFF)
option(CLASSTOP_SDK_INSTALL "Generate install target" ON)

# Set output directories
set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/lib)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/lib)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# Find dependencies
find_package(Protobuf REQUIRED)
find_package(gRPC CONFIG)

if(NOT gRPC_FOUND)
    message(STATUS "gRPC not found via CONFIG, trying MODULE mode")
    find_package(gRPC MODULE)
endif()

# Create interface library (header-only for now)
add_library(ClassTopSDK INTERFACE)
add_library(ClassTopSDK::ClassTopSDK ALIAS ClassTopSDK)

# Set include directories
target_include_directories(ClassTopSDK
    INTERFACE
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
        $<INSTALL_INTERFACE:include>
)

# Set compile features
target_compile_features(ClassTopSDK INTERFACE cxx_std_17)

# Link dependencies
if(gRPC_FOUND)
    target_link_libraries(ClassTopSDK
        INTERFACE
            gRPC::grpc++
            protobuf::libprotobuf
    )
endif()

# Platform-specific settings
if(WIN32)
    target_compile_definitions(ClassTopSDK INTERFACE WIN32_LEAN_AND_MEAN NOMINMAX)
elseif(UNIX AND NOT APPLE)
    target_link_libraries(ClassTopSDK INTERFACE pthread dl)
endif()

# Installation
if(CLASSTOP_SDK_INSTALL)
    include(GNUInstallDirs)
    include(CMakePackageConfigHelpers)

    # Install headers
    install(
        DIRECTORY include/
        DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
        FILES_MATCHING PATTERN "*.h"
    )

    # Install target
    install(
        TARGETS ClassTopSDK
        EXPORT ClassTopSDKTargets
        ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
        LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
        RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    )

    # Export targets
    install(
        EXPORT ClassTopSDKTargets
        FILE ClassTopSDKTargets.cmake
        NAMESPACE ClassTopSDK::
        DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/ClassTopSDK
    )

    # Create config file
    configure_package_config_file(
        ${CMAKE_CURRENT_SOURCE_DIR}/cmake/ClassTopSDKConfig.cmake.in
        ${CMAKE_CURRENT_BINARY_DIR}/ClassTopSDKConfig.cmake
        INSTALL_DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/ClassTopSDK
    )

    # Create version file
    write_basic_package_version_file(
        ${CMAKE_CURRENT_BINARY_DIR}/ClassTopSDKConfigVersion.cmake
        VERSION ${PROJECT_VERSION}
        COMPATIBILITY SameMajorVersion
    )

    # Install config files
    install(
        FILES
            ${CMAKE_CURRENT_BINARY_DIR}/ClassTopSDKConfig.cmake
            ${CMAKE_CURRENT_BINARY_DIR}/ClassTopSDKConfigVersion.cmake
        DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/ClassTopSDK
    )
endif()

# Examples
if(CLASSTOP_SDK_BUILD_EXAMPLES)
    add_subdirectory(examples)
endif()

# Tests
if(CLASSTOP_SDK_BUILD_TESTS)
    enable_testing()
    add_subdirectory(tests)
endif()

# Print configuration summary
message(STATUS "")
message(STATUS "ClassTop C++ Plugin SDK Configuration:")
message(STATUS "  Version: ${PROJECT_VERSION}")
message(STATUS "  C++ Standard: ${CMAKE_CXX_STANDARD}")
message(STATUS "  Build Examples: ${CLASSTOP_SDK_BUILD_EXAMPLES}")
message(STATUS "  Build Tests: ${CLASSTOP_SDK_BUILD_TESTS}")
message(STATUS "  Install: ${CLASSTOP_SDK_INSTALL}")
if(gRPC_FOUND)
    message(STATUS "  gRPC: Found")
else()
    message(STATUS "  gRPC: Not Found (IPC features will be limited)")
endif()
message(STATUS "")
