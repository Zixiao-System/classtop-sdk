/**
 * @file plugin_api.h
 * @brief Plugin API interface for interacting with ClassTop
 *
 * @copyright Copyright (c) 2025 ClassTop Development Team
 * @license MPL-2.0
 */

#pragma once

#include <string>
#include <vector>
#include <map>
#include <functional>
#include <memory>
#include "types.h"

namespace classtop {

/**
 * @brief Callback function type for events
 *
 * @param event_data Event data payload (JSON string)
 */
using EventCallback = std::function<void(const std::string& event_data)>;

/**
 * @brief Plugin API interface for accessing ClassTop features
 *
 * This interface provides methods for accessing courses, schedules, settings,
 * events, and other ClassTop features from C++ plugins.
 *
 * @note All methods may throw PluginError exceptions on failure
 */
class PluginAPI {
public:
    virtual ~PluginAPI() = default;

    // ========== Course API ==========

    /**
     * @brief Get all courses
     *
     * @return Vector of Course objects
     * @throws PermissionDeniedError if 'read:courses' permission is missing
     * @throws PluginApiError if API call fails
     *
     * @example
     * @code
     * auto courses = api_->GetCourses();
     * for (const auto& course : courses) {
     *     std::cout << course.name << " - " << course.teacher << std::endl;
     * }
     * @endcode
     */
    virtual std::vector<Course> GetCourses() = 0;

    /**
     * @brief Get a specific course by ID
     *
     * @param course_id Course ID
     * @return Course object
     * @throws PluginNotFoundError if course not found
     * @throws PermissionDeniedError if 'read:courses' permission is missing
     */
    virtual Course GetCourse(int32_t course_id) = 0;

    /**
     * @brief Add a new course
     *
     * @param name Course name
     * @param teacher Teacher name
     * @param location Course location
     * @param color Color (hex format, e.g., "#1976d2")
     * @param note Additional notes
     * @return ID of the created course
     * @throws PermissionDeniedError if 'modify:courses' permission is missing
     *
     * @example
     * @code
     * int course_id = api_->AddCourse(
     *     "Mathematics",
     *     "Dr. Smith",
     *     "Room 101",
     *     "#1976d2",
     *     "Bring calculator"
     * );
     * @endcode
     */
    virtual int32_t AddCourse(
        const std::string& name,
        const std::string& teacher = "",
        const std::string& location = "",
        const std::string& color = "#1976d2",
        const std::string& note = ""
    ) = 0;

    /**
     * @brief Update an existing course
     *
     * @param course_id Course ID to update
     * @param updates Map of field names to new values
     * @throws PermissionDeniedError if 'modify:courses' permission is missing
     */
    virtual void UpdateCourse(
        int32_t course_id,
        const std::map<std::string, std::string>& updates
    ) = 0;

    /**
     * @brief Delete a course
     *
     * @param course_id Course ID to delete
     * @throws PermissionDeniedError if 'modify:courses' permission is missing
     */
    virtual void DeleteCourse(int32_t course_id) = 0;

    // ========== Schedule API ==========

    /**
     * @brief Get schedule for a specific week
     *
     * @param week Week number
     * @return Map of day_of_week (1-7) to list of schedule entries
     * @throws PermissionDeniedError if 'read:schedules' permission is missing
     *
     * @example
     * @code
     * auto schedule = api_->GetScheduleForWeek(1);
     * for (const auto& [day, entries] : schedule) {
     *     std::cout << "Day " << day << ": " << entries.size() << " classes" << std::endl;
     * }
     * @endcode
     */
    virtual std::map<int32_t, std::vector<ScheduleEntry>> GetScheduleForWeek(int32_t week) = 0;

    /**
     * @brief Add a schedule entry
     *
     * @param course_id Course ID
     * @param day_of_week Day of week (1=Monday, 7=Sunday)
     * @param start_time Start time (HH:MM format)
     * @param end_time End time (HH:MM format)
     * @param weeks List of week numbers
     * @return ID of created schedule entry
     * @throws PermissionDeniedError if 'modify:schedules' permission is missing
     *
     * @example
     * @code
     * int entry_id = api_->AddScheduleEntry(
     *     1,              // course_id
     *     1,              // Monday
     *     "08:00",
     *     "09:40",
     *     {1, 2, 3, 4, 5} // weeks 1-5
     * );
     * @endcode
     */
    virtual int32_t AddScheduleEntry(
        int32_t course_id,
        int32_t day_of_week,
        const std::string& start_time,
        const std::string& end_time,
        const std::vector<int32_t>& weeks
    ) = 0;

    /**
     * @brief Delete a schedule entry
     *
     * @param entry_id Schedule entry ID
     * @throws PermissionDeniedError if 'modify:schedules' permission is missing
     */
    virtual void DeleteScheduleEntry(int32_t entry_id) = 0;

    // ========== Settings API ==========

    /**
     * @brief Get a setting value
     *
     * @param key Setting key
     * @return Setting value (empty string if not found)
     * @throws PermissionDeniedError if 'access:settings' permission is missing
     */
    virtual std::string GetSetting(const std::string& key) = 0;

    /**
     * @brief Set a setting value
     *
     * @param key Setting key
     * @param value Setting value
     * @throws PermissionDeniedError if 'access:settings' permission is missing
     */
    virtual void SetSetting(const std::string& key, const std::string& value) = 0;

    /**
     * @brief Get current week information
     *
     * @return WeekInfo object containing week number and calculation mode
     */
    virtual WeekInfo GetCurrentWeek() = 0;

    // ========== Plugin Storage API ==========

    /**
     * @brief Get plugin-specific data
     *
     * Plugins have their own isolated storage namespace.
     *
     * @param key Data key
     * @return Stored value (empty string if not found)
     *
     * @example
     * @code
     * // Store data
     * api_->SetPluginData("counter", "42");
     *
     * // Retrieve data
     * std::string counter = api_->GetPluginData("counter");
     * @endcode
     */
    virtual std::string GetPluginData(const std::string& key) = 0;

    /**
     * @brief Set plugin-specific data
     *
     * @param key Data key
     * @param value Value to store
     */
    virtual void SetPluginData(const std::string& key, const std::string& value) = 0;

    /**
     * @brief Delete plugin-specific data
     *
     * @param key Data key to delete
     */
    virtual void DeletePluginData(const std::string& key) = 0;

    // ========== Event System ==========

    /**
     * @brief Emit an event
     *
     * @param event_name Event name
     * @param data Event data (JSON string)
     * @throws PermissionDeniedError if 'emit:events' permission is missing
     *
     * @example
     * @code
     * api_->EmitEvent("custom_event", R"({"value": 123})");
     * @endcode
     */
    virtual void EmitEvent(const std::string& event_name, const std::string& data) = 0;

    /**
     * @brief Register event listener
     *
     * @param event_name Event name to listen to
     * @param callback Callback function
     *
     * @example
     * @code
     * api_->On("schedule_update", [](const std::string& data) {
     *     std::cout << "Schedule updated: " << data << std::endl;
     * });
     * @endcode
     */
    virtual void On(const std::string& event_name, EventCallback callback) = 0;

    /**
     * @brief Unregister event listener
     *
     * @param event_name Event name
     * @param callback Callback function to remove
     */
    virtual void Off(const std::string& event_name, EventCallback callback) = 0;

    // ========== Logging API ==========

    /**
     * @brief Log an info message
     *
     * @param message Log message
     */
    virtual void LogInfo(const std::string& message) = 0;

    /**
     * @brief Log a warning message
     *
     * @param message Log message
     */
    virtual void LogWarning(const std::string& message) = 0;

    /**
     * @brief Log an error message
     *
     * @param message Log message
     */
    virtual void LogError(const std::string& message) = 0;

    /**
     * @brief Log a debug message
     *
     * @param message Log message
     */
    virtual void LogDebug(const std::string& message) = 0;
};

} // namespace classtop
