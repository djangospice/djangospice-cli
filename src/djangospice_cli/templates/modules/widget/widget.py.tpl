from djangospice.widget import Widget, widget
$template_import

$namespace_import

@widget
class ${class_name}(Widget):
    $template_configuration

    def get_skeleton(self):
        return super().get_skeleton()

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)
