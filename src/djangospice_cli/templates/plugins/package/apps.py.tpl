from djangospice.package import AppConfig


class $plugin_class_name(AppConfig):
    discover_sources = True
    name = "$module_name"
    label = "$app_label"
    verbose_name = "$verbose_name"


namespace = ${plugin_class_name}.namespace