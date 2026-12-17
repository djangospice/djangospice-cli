from djangospice.live import LiveComponent, component
$template_import

$namespace_import

@component
class ${class_name}(LiveComponent):
    $template_configuration

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)
