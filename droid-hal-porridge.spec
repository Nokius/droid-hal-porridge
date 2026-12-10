# These and other macros are documented in dhd/droid-hal-device.inc
%define device porridge
%define vendor wileyfox
%define vendor_pretty Wileyfox
%define device_pretty Spark
%define installable_zip 1

# 64-bit Android (arm64 kernel, multilib) with an armv7hl Sailfish userspace
%define droid_target_armv7hl 1

%include rpm/dhd/droid-hal-device.inc
