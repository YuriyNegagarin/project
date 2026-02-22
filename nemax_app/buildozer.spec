[app]
title = NEMAX
package.name = nemax
package.domain = org.nemax
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1.0
requirements = python3,kivy,kivymd
orientation = portrait
fullscreen = 0

# Принципиально не выдаем сетевые и гео разрешения
android.permissions = 

[buildozer]
log_level = 2
warn_on_root = 1
