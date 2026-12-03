#!/bin/bash
#
# build-appimage.sh — Build a GoldenNugget AppImage from a PyInstaller bundle.
#
# Usage:
#   ./packaging/appimage/build-appimage.sh [path-to-pyinstaller-bundle]
#
# If no path is given, the default PyInstaller output dir/GoldenNugget is used.
# Requires: linuxdeploy + linuxdeploy-plugin-qt (downloaded automatically).
#
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT"

BUNDLE="${1:-dist/GoldenNugget}"
APPIMAGE_DIR="packaging/appimage"
VERSION="${GITHUB_REF_NAME:-$(cat version.txt | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)}"
VERSION="${VERSION#v}"

if [ ! -d "$BUNDLE" ]; then
    echo "::error::PyInstaller bundle not found: $BUNDLE"
    echo "    Build it first with: python compile.py"
    exit 1
fi

# ---------------------------------------------------------------------------
# Prepare the AppDir
# ---------------------------------------------------------------------------
APPDIR="$(mktemp -d)/GoldenNugget.AppDir"
mkdir -p "$APPDIR/opt/goldennugget" \
         "$APPDIR/usr/bin" \
         "$APPDIR/usr/share/applications" \
         "$APPDIR/usr/share/icons/hicolor/256x256/apps"

# Copy the whole PyInstaller onedir bundle into the AppDir.
cp -a "$BUNDLE/." "$APPDIR/opt/goldennugget/"

# AppRun entry point.
cp "$APPIMAGE_DIR/AppRun" "$APPDIR/AppRun"
chmod +x "$APPDIR/AppRun"

# usr/bin/goldennugget wrapper so the desktop file's Exec=goldennugget works
# once the AppImage is integrated into the host system.
ln -sf ../AppRun "$APPDIR/usr/bin/goldennugget"

# Desktop file + icon (installed at AppDir root and under usr/share).
cp "$APPIMAGE_DIR/GoldenNugget.desktop" "$APPDIR/GoldenNugget.desktop"
cp "$APPIMAGE_DIR/GoldenNugget.desktop" "$APPDIR/usr/share/applications/GoldenNugget.desktop"
cp "$APPIMAGE_DIR/goldennugget.png" "$APPDIR/goldennugget.png"
cp "$APPIMAGE_DIR/goldennugget.png" "$APPDIR/usr/share/icons/hicolor/256x256/apps/goldennugget.png"

# ---------------------------------------------------------------------------
# Download linuxdeploy + Qt plugin
# ---------------------------------------------------------------------------
TOOL_DIR="$(mktemp -d)"
cd "$TOOL_DIR"

echo "::group::Downloading linuxdeploy"
curl --fail --location --retry 3 --output linuxdeploy-x86_64.AppImage \
    "https://github.com/linuxdeploy/linuxdeploy/releases/download/continuous/linuxdeploy-x86_64.AppImage"
chmod +x linuxdeploy-x86_64.AppImage

echo "::group::Downloading linuxdeploy-plugin-qt"
curl --fail --location --retry 3 --output linuxdeploy-plugin-qt-x86_64.AppImage \
    "https://github.com/linuxdeploy/linuxdeploy-plugin-qt/releases/download/continuous/linuxdeploy-plugin-qt-x86_64.AppImage"
chmod +x linuxdeploy-plugin-qt-x86_64.AppImage
echo "::endgroup::"

# ---------------------------------------------------------------------------
# Package the AppImage
# ---------------------------------------------------------------------------
echo "::group::Running linuxdeploy"
export APPDIR
./linuxdeploy-x86_64.AppImage \
    --appdir "$APPDIR" \
    --desktop-file "$APPIMAGE_DIR/GoldenNugget.desktop" \
    --icon-file "$APPIMAGE_DIR/goldennugget.png" \
    --appimage-name "GoldenNugget-${VERSION}-x86_64.AppImage" \
    --output appimage \
    --plugin qt
echo "::endgroup::"

# Copy the result next to the bundle output so CI can pick it up.
OUTPUT_DIR="dist/appimage"
mkdir -p "$OUTPUT_DIR"
cp "$APPDIR"/*.AppImage "$OUTPUT_DIR/"
echo "::notice::AppImage built: $OUTPUT_DIR/GoldenNugget-${VERSION}-x86_64.AppImage"
