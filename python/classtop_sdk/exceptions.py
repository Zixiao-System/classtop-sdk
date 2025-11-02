"""
Exception classes for ClassTop plugin SDK
"""


class PluginError(Exception):
    """Base exception for all plugin errors"""

    def __init__(self, message: str, code: str = "UNKNOWN_ERROR"):
        self.message = message
        self.code = code
        super().__init__(self.message)


class PluginLoadError(PluginError):
    """Raised when plugin fails to load"""

    def __init__(self, message: str):
        super().__init__(message, "PLUGIN_LOAD_ERROR")


class PluginApiError(PluginError):
    """Raised when API call fails"""

    def __init__(self, message: str, api_name: str = ""):
        self.api_name = api_name
        super().__init__(message, "API_ERROR")


class PermissionDeniedError(PluginError):
    """Raised when plugin lacks required permissions"""

    def __init__(self, permission: str):
        self.permission = permission
        message = f"Permission denied: {permission}"
        super().__init__(message, "PERMISSION_DENIED")


class PluginTimeoutError(PluginError):
    """Raised when plugin operation times out"""

    def __init__(self, operation: str, timeout: float):
        self.operation = operation
        self.timeout = timeout
        message = f"Operation '{operation}' timed out after {timeout}s"
        super().__init__(message, "TIMEOUT")


class PluginNotFoundError(PluginError):
    """Raised when plugin is not found"""

    def __init__(self, plugin_id: str):
        self.plugin_id = plugin_id
        message = f"Plugin not found: {plugin_id}"
        super().__init__(message, "NOT_FOUND")


class InvalidRequestError(PluginError):
    """Raised when request is invalid"""

    def __init__(self, message: str):
        super().__init__(message, "INVALID_REQUEST")


class AuthenticationError(PluginError):
    """Raised when authentication fails"""

    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, "AUTHENTICATION_FAILED")


class RateLimitError(PluginError):
    """Raised when rate limit is exceeded"""

    def __init__(self, limit: int, window: float):
        self.limit = limit
        self.window = window
        message = f"Rate limit exceeded: {limit} requests per {window}s"
        super().__init__(message, "RATE_LIMIT_EXCEEDED")


class InternalError(PluginError):
    """Raised for internal plugin errors"""

    def __init__(self, message: str):
        super().__init__(message, "INTERNAL_ERROR")
