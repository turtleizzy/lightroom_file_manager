#!/bin/bash

# Build script for Lightroom File Manager AppImage

set -e  # Exit on any error

echo "=== Lightroom File Manager AppImage Build Script ==="
echo

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf build/
rm -rf dist/
rm -f *.AppImage

# Install dependencies if not already installed
echo "Installing system dependencies..."
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv fuse libgl1-mesa-glx wget

# Create virtual environment for building
echo "Creating build environment..."
python3 -m venv build_env
source build_env/bin/activate

# Upgrade pip and install build tools
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install PySide6 qdarkstyle

# Download and install linuxdeployqt
echo "Installing linuxdeployqt..."
wget -q https://github.com/probonopd/linuxdeployqt/releases/download/continuous/linuxdeployqt-continuous-x86_64.AppImage -O linuxdeployqt.AppImage
chmod +x linuxdeployqt.AppImage

# Set up AppDir structure
echo "Setting up AppDir..."
mkdir -p AppDir/usr/share/applications
mkdir -p AppDir/usr/share/icons/hicolor/scalable/apps
mkdir -p AppDir/usr/share/metainfo
mkdir -p AppDir/usr/bin
mkdir -p AppDir/usr/lib

# Copy desktop file
cp AppDir/lightroom-file-manager.desktop AppDir/usr/share/applications/

# Copy icon
cp AppDir/lightroom-file-manager.svg AppDir/usr/share/icons/hicolor/scalable/apps/

# Create AppImage entry point
cat > AppDir/usr/bin/lightroom-file-manager << 'EOF'
#!/usr/bin/env python3
import sys
import os

# Add the AppDir to Python path
app_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(app_dir, 'usr', 'lib'))

# Import and run the application
from src.main import main
main()
EOF

chmod +x AppDir/usr/bin/lightroom-file-manager

# Copy source code to AppDir
echo "Copying source code..."
mkdir -p AppDir/usr/lib
cp -r src AppDir/usr/lib/

# Create AppRun script
cat > AppDir/AppRun << 'EOF'
#!/bin/bash

# AppRun script for File Manager AppImage

# Set the AppDir path
APPDIR="$(dirname "$(readlink -f "${0}")")"

# Change to AppDir
cd "${APPDIR}"

# Set environment variables
export PATH="${APPDIR}/usr/bin:${PATH}"
export LD_LIBRARY_PATH="${APPDIR}/usr/lib:${LD_LIBRARY_PATH}"
export QT_QPA_PLATFORM_PLUGIN_PATH="${APPDIR}/usr/lib/qt6/plugins/platforms"
export QT_QPA_PLATFORMTHEME="qt6ct"

# Execute the application
exec "${APPDIR}/usr/bin/lightroom-file-manager" "$@"
EOF

chmod +x AppDir/AppRun

# Build the AppImage using linuxdeployqt
echo "Building AppImage..."
./linuxdeployqt.AppImage AppDir/usr/share/applications/lightroom-file-manager.desktop -appimage -qmake=$(which qmake6)

# Cleanup
echo "Cleaning up..."
rm -f linuxdeployqt.AppImage
deactivate
rm -rf build_env/

echo
echo "=== AppImage Build Complete ==="
echo "Your AppImage should be available as: $(ls -1 *.AppImage 2>/dev/null | head -1)"
echo
echo "To run the AppImage:"
echo "  chmod +x lightroom-file-manager*.AppImage"
echo "  ./lightroom-file-manager*.AppImage"
