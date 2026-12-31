# From dhd/droid-hal-@DEVICE@.spec.template.
# Macros are documented in dhd/droid-hal-device.inc.

%define device beryllium
%define vendor xiaomi

%define vendor_pretty Xiaomi
%define device_pretty Poco F1

# LVM boot/recovery images come from hybris/droid-hal-img-boot,
# replacing installable_zip as in the HADK (factory.md).
%define have_custom_img_boot 1
%define have_custom_img_recovery 1

# The LOS 17.1 system partition is a system-as-root image, but the vendor fstab
# lists it as /system, so makefstab would mount the whole image on /system
# (droid-hal-early-init.sh then fails). droid-config ships
# system_root.mount + a bind system.mount instead (hybris/droid-configs/sparse).
%define makefstab_skip_entries /system

# aarch64 Android base (TARGET_ARCH := arm64); see dhd/droid-hal-device.inc
%define droid_target_aarch64 1

# droid-config's qcrild_beryllium.rc preloads the qcrild shim from the device
# tree (hidlshim/); without the library qcrild would not start, so stop here.
%define custom_build_cmds \
test -f %{android_root}/out/target/product/%{device}/system/lib64/libhidlshim_beryllium.so || \
    { echo "libhidlshim_beryllium.so not built: make libhidlshim_beryllium"; exit 1; }

%include rpm/dhd/droid-hal-device.inc
