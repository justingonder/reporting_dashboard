from utils import plugins

PLUGIN_NAME = 'Reporting Dashboard'
DISPLAY_NAME = 'Reporting Dashboard'
DESCRIPTION = 'A dashboard for press managers to monitor journal activity.'
AUTHOR = 'Jules'
VERSION = '0.1'
SHORT_NAME = 'reporting_dashboard'
MANAGER_URL = 'reporting_dashboard_index'
JANEWAY_VERSION = "1.8.0"

class ReportingDashboardPlugin(plugins.Plugin):
    plugin_name = PLUGIN_NAME
    display_name = DISPLAY_NAME
    description = DESCRIPTION
    author = AUTHOR
    short_name = SHORT_NAME
    manager_url = MANAGER_URL
    version = VERSION
    janeway_version = JANEWAY_VERSION

def install():
    ReportingDashboardPlugin.install()

def hook_registry():
    return {}

def register_for_events():
    pass
