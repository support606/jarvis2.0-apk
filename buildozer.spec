[app]
title = Jarvis AR
package.name = jarvisar
package.domain = org.jarvis
source.dir = .
source.include_exts = py

version = 0.1

requirements = python3,kivy,opencv,mediapipe,pyttsx3,speechrecognition,numpy
orientation = portrait
fullscreen = 1

android.permissions = CAMERA,RECORD_AUDIO,INTERNET,WAKE_LOCK
android.api = 33
android.minapi = 24

[buildozer]
log_level = 2
warn_on_root = 1
