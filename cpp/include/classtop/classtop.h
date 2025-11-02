/**
 * @file classtop.h
 * @brief Main header file for ClassTop C++ Plugin SDK
 *
 * Include this file to get access to all ClassTop plugin SDK features.
 *
 * @copyright Copyright (c) 2025 ClassTop Development Team
 * @license MPL-2.0
 */

#pragma once

// Core plugin classes
#include "plugin.h"
#include "plugin_api.h"

// Type definitions
#include "types.h"

// Exception classes
#include "exceptions.h"

/**
 * @namespace classtop
 * @brief ClassTop plugin SDK namespace
 */
namespace classtop {

/**
 * @brief SDK version string
 */
constexpr const char* SDK_VERSION = "1.0.0";

/**
 * @brief SDK version number (major * 10000 + minor * 100 + patch)
 */
constexpr int SDK_VERSION_NUMBER = 10000;

/**
 * @brief Get SDK version string
 * @return SDK version
 */
inline const char* GetSDKVersion() {
    return SDK_VERSION;
}

/**
 * @brief Get SDK version number
 * @return SDK version as integer
 */
inline int GetSDKVersionNumber() {
    return SDK_VERSION_NUMBER;
}

} // namespace classtop
