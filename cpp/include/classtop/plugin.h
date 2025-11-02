/**
 * @file plugin.h
 * @brief Base plugin class for ClassTop C++ plugins
 *
 * @copyright Copyright (c) 2025 ClassTop Development Team
 * @license MPL-2.0
 */

#pragma once

#include <string>
#include <memory>
#include <map>
#include "plugin_api.h"

namespace classtop {

/**
 * @brief Base class for all ClassTop plugins
 *
 * All C++ plugins must inherit from this class and implement the required
 * lifecycle methods.
 *
 * @example
 * @code
 * class MyPlugin : public classtop::Plugin {
 * public:
 *     MyPlugin(std::shared_ptr<PluginAPI> api) : Plugin(api) {}
 *
 *     void OnEnable() override {
 *         api_->LogInfo("Plugin enabled!");
 *     }
 *
 *     void OnDisable() override {
 *         api_->LogInfo("Plugin disabled!");
 *     }
 *
 *     std::string GetId() const override {
 *         return "com.example.myplugin";
 *     }
 * };
 *
 * CLASSTOP_PLUGIN_EXPORT(MyPlugin)
 * @endcode
 */
class Plugin {
public:
    /**
     * @brief Construct a new Plugin object
     * @param api PluginAPI instance for interacting with ClassTop
     */
    explicit Plugin(std::shared_ptr<PluginAPI> api) : api_(api) {}

    /**
     * @brief Virtual destructor
     */
    virtual ~Plugin() = default;

    /**
     * @brief Called when plugin is enabled
     *
     * This is where you should initialize your plugin, register event listeners,
     * and set up any resources.
     */
    virtual void OnEnable() = 0;

    /**
     * @brief Called when plugin is disabled
     *
     * This is where you should clean up resources, unregister event listeners,
     * and save any necessary state.
     */
    virtual void OnDisable() = 0;

    /**
     * @brief Save plugin state for hot reload
     *
     * Override this method to save custom state that should persist
     * across plugin reloads.
     *
     * @return JSON string containing plugin state
     */
    virtual std::string OnSave() {
        return "{}";
    }

    /**
     * @brief Restore plugin state after hot reload
     *
     * Override this method to restore custom state after a plugin reload.
     *
     * @param state JSON string with previously saved state
     */
    virtual void OnRestore(const std::string& state) {
        // Default implementation does nothing
        (void)state;
    }

    /**
     * @brief Called when plugin configuration changes
     *
     * @param key Configuration key that changed
     * @param value New configuration value
     */
    virtual void OnConfigChange(const std::string& key, const std::string& value) {
        // Default implementation does nothing
        (void)key;
        (void)value;
    }

    /**
     * @brief Get plugin identifier
     * @return Unique plugin ID
     */
    virtual std::string GetId() const = 0;

    /**
     * @brief Get plugin version
     * @return Plugin version string
     */
    virtual std::string GetVersion() const {
        return "1.0.0";
    }

protected:
    /// PluginAPI instance for accessing ClassTop features
    std::shared_ptr<PluginAPI> api_;

    /// Plugin configuration
    std::map<std::string, std::string> config_;

    /// Plugin state
    std::map<std::string, std::string> state_;
};

/**
 * @brief Plugin factory function type
 */
using CreatePluginFunc = Plugin*(*)(std::shared_ptr<PluginAPI>);

/**
 * @brief Plugin export macro for Windows
 */
#ifdef _WIN32
    #define CLASSTOP_EXPORT __declspec(dllexport)
#else
    #define CLASSTOP_EXPORT __attribute__((visibility("default")))
#endif

/**
 * @brief Export plugin factory function
 *
 * Use this macro at the end of your plugin implementation to export
 * the plugin creation function.
 *
 * @param PluginClass Your plugin class name
 *
 * @example
 * @code
 * CLASSTOP_PLUGIN_EXPORT(MyPlugin)
 * @endcode
 */
#define CLASSTOP_PLUGIN_EXPORT(PluginClass) \
    extern "C" { \
        CLASSTOP_EXPORT classtop::Plugin* CreatePlugin(std::shared_ptr<classtop::PluginAPI> api) { \
            return new PluginClass(api); \
        } \
        CLASSTOP_EXPORT void DestroyPlugin(classtop::Plugin* plugin) { \
            delete plugin; \
        } \
        CLASSTOP_EXPORT const char* GetPluginSDKVersion() { \
            return "1.0.0"; \
        } \
    }

} // namespace classtop
