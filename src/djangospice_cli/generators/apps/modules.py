from typing import Any

from djangospice_cli.utils import safe_path, pascal_case, snake_case
from djangospice_cli.generators.generator import Generator
from djangospice_cli.generators.mixins import TemplateScaffoldMixin, NamespacedTemplateMixin
from djangospice_cli.generators.decorators import register_generator


class ModuleGenerator(Generator):

    module_directory = None
    apps_directory = "apps"

    
    def output_directory(self):
        apps_root = safe_path(self.project_root, self.apps_directory)

        if self.custom_path:
            base = safe_path(self.project_root, self.custom_path)
        elif self.app:
            base = safe_path(apps_root, self.app)
        else:
            base = apps_root

        if self.module_directory:
            base = safe_path(base, self.module_directory)

        return base


    def build_content(self):
        """
        Render the module's source content.
        """
        return self.render_template()

    def generate(self):
        """
        Prepare the Python module without writing it.
        """
        content = self.build_content()

        filename = f"{self.file_name}.py"

        target = self.output_file(filename)

        self.prepare_file(
            filename,
            content,
        )

        return self.result([target])


@register_generator
class WidgetGenerator(NamespacedTemplateMixin, TemplateScaffoldMixin, ModuleGenerator):
    name = "widget"
    command = "make:widget"
    description = "Create a Djangospice widget."

    module_directory = "widgets"
    template_directory = "modules/widget"
    default_template = "widget.py.tpl"

    companion_template = "widget.html.tpl"
    template_subdirectory = "widgets"


@register_generator
class ComponentGenerator(NamespacedTemplateMixin, TemplateScaffoldMixin, ModuleGenerator):
    name = "component"
    command = "make:component"
    description = "Create a Djangospice component."

    module_directory = "components"
    template_directory = "modules/component"
    default_template = "component.py.tpl"

    companion_template = "component.html.tpl"
    template_subdirectory = "components"


@register_generator
class ViewGenerator(NamespacedTemplateMixin, TemplateScaffoldMixin, ModuleGenerator):
    name = "view"
    command = "make:view"
    description = "Create a Djangospice view."

    module_directory = "views"
    template_directory = "modules/view"
    default_template = "view.py.tpl"

    companion_template = "view.html.tpl"
    template_subdirectory = "views"


@register_generator
class EventGenerator(ModuleGenerator):
    name = "event"
    command = "make:event"
    description = "Create a Djangospice event."

    module_directory = "events"
    template_directory = "modules/event"
    default_template = "event.py.tpl"


@register_generator
class ListenerGenerator(ModuleGenerator):
    name = "listener"
    command = "make:listener"
    description = "Create a Djangospice event listener."

    module_directory = "listeners"
    template_directory = "modules/listener"
    default_template = "listener.py.tpl"

    
    def context(self):
        """Build the listener template context."""

        context = super().context()
        event_name = self.options.get("event")
       
      

        if event_name:
          

            event_class = pascal_case(event_name)
            event_file = snake_case(event_name)
            app_name = snake_case(self.app)

            context.update({
                "event_class": event_class,
                "event_file": event_file,
                "has_event": True,
                "event_import": (
                    f"from apps.{app_name}.events.{event_file} "
                    f"import {event_class}"
                    if self.app
                    else f"from events.{event_file} import {event_class}"
                ),
                "listener_decorator": f"@listen({event_class})",
            })
        else:
            context.update({
                "event_class": Any,
                "event_file": "",
                "has_event": False,
                "event_import": "",
                "listener_decorator": "",
            })

        return context


@register_generator
class JobGenerator(ModuleGenerator):
    name = "job"
    command = "make:job"
    description = "Create a Djangospice job."

    module_directory = "jobs"
    template_directory = "modules/job"
    default_template = "job.py.tpl"


@register_generator
class NotificationGenerator(ModuleGenerator):
    name = "notification"
    command = "make:notification"
    description = "Create a Djangospice notification."

    module_directory = "notifications"
    template_directory = "modules/notification"
    default_template = "notification.py.tpl"


@register_generator
class MailGenerator(ModuleGenerator):
    name = "mail"
    command = "make:mail"
    description = "Create a Djangospice mailable."

    module_directory = "mails"
    template_directory = "modules/mail"
    default_template = "mail.py.tpl"
    template_subdirectory = "mails"


@register_generator
class ModelGenerator(ModuleGenerator):
    name = "model"
    command = "make:model"
    description = "Create a Djangospice model."

    module_directory = "models"
    template_directory = "modules/model"
    default_template = "model.py.tpl"


@register_generator
class ScheduleGenerator(Generator):
    name = "schedule"
    command = "make:schedule"
    description = "Create an application's schedule registration module."

    template_directory = "modules/schedule"
    default_template = "schedule.py.tpl"

    def generate(self):

        if not self.app:
            raise ValueError(
                "An application is required to generate a schedule module."
            )

        output_path = safe_path(
            self.project_root,
            "apps",
            self.app,
            "schedule.py",
        )

        # Incremental adoption: never overwrite an existing module.
        if output_path.exists():
            return self.result([])

        self.prepare_artifact(
            output_path,
            self.render_template(self.default_template),
        )

        return self.result([output_path])

