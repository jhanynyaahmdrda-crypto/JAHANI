[app]
title = JAHANI
package.name = jahani
package.domain = org.jahani
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
version = 0.1
requirements = python3,kivy==2.3.2,pyjnius,arabic-reshaper,python-bidi==0.4.2,six
orientation = portrait
android.api = 35
android.build_tools_version = 35.0.0
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1

# Rebuild trigger: Kivy 2.3.2 supports Python 3.14
