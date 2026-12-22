#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
id=io.github.asbaryshev.orbitcalc
python3 -m PyInstaller --clean --noconfirm --windowed --name OrbitCalc \
    --osx-bundle-identifier "$id" main.py
app=dist/OrbitCalc.app
/usr/libexec/PlistBuddy -c 'Set :CFBundleShortVersionString 1.0.0' "$app/Contents/Info.plist"
codesign --force --sign - "$app"
codesign --verify --deep --strict "$app"
"$app/Contents/MacOS/OrbitCalc" --self-test
pkgbuild --component "$app" --install-location /Applications \
    --identifier "$id" --version 1.0.0 "dist/OrbitCalc-1.0.0-$(uname -m).pkg"
