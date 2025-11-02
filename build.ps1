# ClassTop SDK Build Script for Windows
# Builds both Python and C++ SDK components

param(
    [switch]$PythonOnly,
    [switch]$CppOnly,
    [switch]$WithProto,
    [switch]$Help
)

$ErrorActionPreference = "Stop"

function Print-Info {
    param([string]$Message)
    Write-Host "[INFO] $Message" -ForegroundColor Green
}

function Print-Error {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

function Print-Warning {
    param([string]$Message)
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

if ($Help) {
    Write-Host "ClassTop SDK Build Script"
    Write-Host ""
    Write-Host "Usage: .\build.ps1 [OPTIONS]"
    Write-Host ""
    Write-Host "Options:"
    Write-Host "  -PythonOnly    Build only Python SDK"
    Write-Host "  -CppOnly       Build only C++ SDK"
    Write-Host "  -WithProto     Generate Protocol Buffers"
    Write-Host "  -Help          Show this help message"
    exit 0
}

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  ClassTop SDK Build Script" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

Print-Info "Detected platform: Windows"

# Build Python SDK
function Build-PythonSDK {
    Print-Info "Building Python SDK..."
    Push-Location python

    try {
        # Check Python version
        $pythonVersion = python --version
        Print-Info "Python version: $pythonVersion"

        # Install build dependencies
        Print-Info "Installing build dependencies..."
        python -m pip install --upgrade pip setuptools wheel build

        # Build package
        Print-Info "Building Python package..."
        python -m build

        Print-Info "Python SDK built successfully!"
        Print-Info "Package located at: python\dist\"
    }
    finally {
        Pop-Location
    }
}

# Build C++ SDK
function Build-CppSDK {
    Print-Info "Building C++ SDK..."
    Push-Location cpp

    try {
        # Create build directory
        if (!(Test-Path "build")) {
            New-Item -ItemType Directory -Path "build" | Out-Null
        }
        Push-Location build

        try {
            # Configure with CMake
            Print-Info "Configuring with CMake..."
            cmake .. `
                -DCLASSTOP_SDK_BUILD_EXAMPLES=ON `
                -DCLASSTOP_SDK_BUILD_TESTS=OFF

            # Build
            Print-Info "Building C++ SDK..."
            cmake --build . --config Release

            Print-Info "C++ SDK built successfully!"
            Print-Info "Build located at: cpp\build\"
        }
        finally {
            Pop-Location
        }
    }
    finally {
        Pop-Location
    }
}

# Generate Protocol Buffers
function Generate-Proto {
    Print-Info "Generating Protocol Buffers..."

    if (!(Get-Command protoc -ErrorAction SilentlyContinue)) {
        Print-Warning "protoc not found, skipping proto generation"
        return
    }

    Push-Location proto

    try {
        # Generate Python
        Print-Info "Generating Python protobuf..."
        protoc --python_out=..\python\classtop_sdk\ classtop_plugin.proto

        # Generate C++
        Print-Info "Generating C++ protobuf..."
        protoc --cpp_out=..\cpp\src\ classtop_plugin.proto

        Print-Info "Protocol Buffers generated successfully!"
    }
    finally {
        Pop-Location
    }
}

# Main build process
$buildPython = -not $CppOnly
$buildCpp = -not $PythonOnly

# Generate proto if requested
if ($WithProto) {
    Generate-Proto
}

# Build Python SDK
if ($buildPython) {
    Build-PythonSDK
}

# Build C++ SDK
if ($buildCpp) {
    Build-CppSDK
}

Write-Host ""
Print-Info "========================================="
Print-Info "  Build completed successfully!"
Print-Info "========================================="
Write-Host ""

# Show next steps
Print-Info "Next steps:"
if ($buildPython) {
    Write-Host "  - Install Python SDK: pip install python\dist\classtop_sdk-*.whl"
}
if ($buildCpp) {
    Write-Host "  - Install C++ SDK: cd cpp\build && cmake --install ."
}
Write-Host ""
