#!/usr/bin/env bash

# ClassTop SDK Build Script
# Builds both Python and C++ SDK components

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "========================================="
echo "  ClassTop SDK Build Script"
echo "========================================="
echo ""

# Function to print colored messages
print_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Detect OS
OS="$(uname -s)"
case "${OS}" in
    Linux*)     PLATFORM=Linux;;
    Darwin*)    PLATFORM=macOS;;
    MINGW*|MSYS*|CYGWIN*)  PLATFORM=Windows;;
    *)          PLATFORM="UNKNOWN:${OS}"
esac

print_info "Detected platform: $PLATFORM"

# Build Python SDK
build_python_sdk() {
    print_info "Building Python SDK..."
    cd python

    # Check Python version
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    print_info "Python version: $PYTHON_VERSION"

    # Install build dependencies
    print_info "Installing build dependencies..."
    pip install --upgrade pip setuptools wheel build

    # Build package
    print_info "Building Python package..."
    python3 -m build

    print_info "Python SDK built successfully!"
    print_info "Package located at: python/dist/"

    cd ..
}

# Build C++ SDK
build_cpp_sdk() {
    print_info "Building C++ SDK..."
    cd cpp

    # Create build directory
    mkdir -p build
    cd build

    # Configure with CMake
    print_info "Configuring with CMake..."
    cmake .. \
        -DCLASSTOP_SDK_BUILD_EXAMPLES=ON \
        -DCLASSTOP_SDK_BUILD_TESTS=OFF

    # Build
    print_info "Building C++ SDK..."
    cmake --build . --config Release

    print_info "C++ SDK built successfully!"
    print_info "Build located at: cpp/build/"

    cd ../..
}

# Generate Protocol Buffers
generate_proto() {
    print_info "Generating Protocol Buffers..."

    if ! command -v protoc &> /dev/null; then
        print_warning "protoc not found, skipping proto generation"
        return
    fi

    cd proto

    # Generate Python
    print_info "Generating Python protobuf..."
    protoc --python_out=../python/classtop_sdk/ classtop_plugin.proto

    # Generate C++
    print_info "Generating C++ protobuf..."
    protoc --cpp_out=../cpp/src/ classtop_plugin.proto

    print_info "Protocol Buffers generated successfully!"

    cd ..
}

# Main build process
main() {
    # Parse command line arguments
    BUILD_PYTHON=true
    BUILD_CPP=true
    BUILD_PROTO=false

    while [[ $# -gt 0 ]]; do
        case $1 in
            --python-only)
                BUILD_CPP=false
                shift
                ;;
            --cpp-only)
                BUILD_PYTHON=false
                shift
                ;;
            --with-proto)
                BUILD_PROTO=true
                shift
                ;;
            --help)
                echo "Usage: $0 [OPTIONS]"
                echo ""
                echo "Options:"
                echo "  --python-only    Build only Python SDK"
                echo "  --cpp-only       Build only C++ SDK"
                echo "  --with-proto     Generate Protocol Buffers"
                echo "  --help           Show this help message"
                exit 0
                ;;
            *)
                print_error "Unknown option: $1"
                exit 1
                ;;
        esac
    done

    # Generate proto if requested
    if [ "$BUILD_PROTO" = true ]; then
        generate_proto
    fi

    # Build Python SDK
    if [ "$BUILD_PYTHON" = true ]; then
        build_python_sdk
    fi

    # Build C++ SDK
    if [ "$BUILD_CPP" = true ]; then
        build_cpp_sdk
    fi

    echo ""
    print_info "========================================="
    print_info "  Build completed successfully!"
    print_info "========================================="
    echo ""

    # Show next steps
    print_info "Next steps:"
    if [ "$BUILD_PYTHON" = true ]; then
        echo "  - Install Python SDK: pip install python/dist/classtop_sdk-*.whl"
    fi
    if [ "$BUILD_CPP" = true ]; then
        echo "  - Install C++ SDK: cd cpp/build && sudo make install"
    fi
    echo ""
}

# Run main
main "$@"
