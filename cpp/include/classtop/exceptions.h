/**
 * @file exceptions.h
 * @brief Exception classes for ClassTop plugin SDK
 *
 * @copyright Copyright (c) 2025 ClassTop Development Team
 * @license MPL-2.0
 */

#pragma once

#include <stdexcept>
#include <string>

namespace classtop {

/**
 * @brief Base exception for all plugin errors
 */
class PluginError : public std::runtime_error {
public:
    explicit PluginError(const std::string& message, const std::string& code = "UNKNOWN_ERROR")
        : std::runtime_error(message), code_(code) {}

    const std::string& code() const noexcept { return code_; }

private:
    std::string code_;
};

/**
 * @brief Exception raised when plugin fails to load
 */
class PluginLoadError : public PluginError {
public:
    explicit PluginLoadError(const std::string& message)
        : PluginError(message, "PLUGIN_LOAD_ERROR") {}
};

/**
 * @brief Exception raised when API call fails
 */
class PluginApiError : public PluginError {
public:
    explicit PluginApiError(const std::string& message, const std::string& api_name = "")
        : PluginError(message, "API_ERROR"), api_name_(api_name) {}

    const std::string& api_name() const noexcept { return api_name_; }

private:
    std::string api_name_;
};

/**
 * @brief Exception raised when plugin lacks required permissions
 */
class PermissionDeniedError : public PluginError {
public:
    explicit PermissionDeniedError(const std::string& permission)
        : PluginError("Permission denied: " + permission, "PERMISSION_DENIED"),
          permission_(permission) {}

    const std::string& permission() const noexcept { return permission_; }

private:
    std::string permission_;
};

/**
 * @brief Exception raised when plugin operation times out
 */
class PluginTimeoutError : public PluginError {
public:
    PluginTimeoutError(const std::string& operation, double timeout)
        : PluginError("Operation '" + operation + "' timed out after " +
                     std::to_string(timeout) + "s", "TIMEOUT"),
          operation_(operation), timeout_(timeout) {}

    const std::string& operation() const noexcept { return operation_; }
    double timeout() const noexcept { return timeout_; }

private:
    std::string operation_;
    double timeout_;
};

/**
 * @brief Exception raised when plugin is not found
 */
class PluginNotFoundError : public PluginError {
public:
    explicit PluginNotFoundError(const std::string& plugin_id)
        : PluginError("Plugin not found: " + plugin_id, "NOT_FOUND"),
          plugin_id_(plugin_id) {}

    const std::string& plugin_id() const noexcept { return plugin_id_; }

private:
    std::string plugin_id_;
};

/**
 * @brief Exception raised when request is invalid
 */
class InvalidRequestError : public PluginError {
public:
    explicit InvalidRequestError(const std::string& message)
        : PluginError(message, "INVALID_REQUEST") {}
};

/**
 * @brief Exception raised when authentication fails
 */
class AuthenticationError : public PluginError {
public:
    explicit AuthenticationError(const std::string& message = "Authentication failed")
        : PluginError(message, "AUTHENTICATION_FAILED") {}
};

/**
 * @brief Exception raised when rate limit is exceeded
 */
class RateLimitError : public PluginError {
public:
    RateLimitError(int32_t limit, double window)
        : PluginError("Rate limit exceeded: " + std::to_string(limit) +
                     " requests per " + std::to_string(window) + "s", "RATE_LIMIT_EXCEEDED"),
          limit_(limit), window_(window) {}

    int32_t limit() const noexcept { return limit_; }
    double window() const noexcept { return window_; }

private:
    int32_t limit_;
    double window_;
};

/**
 * @brief Exception raised for internal plugin errors
 */
class InternalError : public PluginError {
public:
    explicit InternalError(const std::string& message)
        : PluginError(message, "INTERNAL_ERROR") {}
};

} // namespace classtop
