/**
 * @file types.h
 * @brief Type definitions for ClassTop plugin SDK
 *
 * @copyright Copyright (c) 2025 ClassTop Development Team
 * @license MPL-2.0
 */

#pragma once

#include <string>
#include <vector>
#include <map>
#include <cstdint>

namespace classtop {

/**
 * @brief Course information
 */
struct Course {
    int32_t id;                     ///< Course ID
    std::string name;               ///< Course name
    std::string teacher;            ///< Teacher name
    std::string location;           ///< Course location
    std::string color;              ///< Course color (hex format)
    std::string note;               ///< Additional notes
};

/**
 * @brief Schedule entry information
 */
struct ScheduleEntry {
    int32_t id;                     ///< Schedule entry ID
    int32_t course_id;              ///< Associated course ID
    int32_t day_of_week;            ///< Day of week (1=Monday, 7=Sunday)
    std::string start_time;         ///< Start time (HH:MM)
    std::string end_time;           ///< End time (HH:MM)
    std::vector<int32_t> weeks;     ///< Applicable week numbers
};

/**
 * @brief Current week information
 */
struct WeekInfo {
    int32_t week;                       ///< Current week number
    std::string calculation_mode;       ///< Week calculation mode (auto/manual)
    std::string semester_start_date;    ///< Semester start date (YYYY-MM-DD)
};

/**
 * @brief Plugin metadata
 */
struct PluginMetadata {
    std::string id;                 ///< Unique plugin identifier
    std::string name;               ///< Plugin display name
    std::string version;            ///< Plugin version
    std::string author;             ///< Plugin author
    std::string description;        ///< Plugin description
    std::string homepage;           ///< Plugin homepage URL
    std::string language;           ///< Plugin language (python/cpp)
};

/**
 * @brief Plugin state information
 */
struct PluginState {
    bool enabled = false;           ///< Whether plugin is enabled
    bool loaded = false;            ///< Whether plugin is loaded
    std::string version;            ///< Plugin version
    int64_t last_enabled = 0;       ///< Last enable timestamp
    int64_t last_disabled = 0;      ///< Last disable timestamp
    std::string error_message;      ///< Last error message if any
};

/**
 * @brief Event data structure
 */
struct EventData {
    std::string event_name;         ///< Event name
    std::string data;               ///< Event data payload (JSON)
    int64_t timestamp;              ///< Event timestamp
    std::string source;             ///< Event source
};

} // namespace classtop
