# Janeway Reporting Dashboard Plugin

This plugin provides a reporting dashboard for Janeway press managers to monitor journal activity.

## Installation

1.  Clone this repository into the `plugins` directory of your Janeway installation:
    ```bash
    git clone https://github.com/your-username/reporting-dashboard.git reporting_dashboard
    ```
2.  From the `src` directory of your Janeway installation, run the following command to install the plugin:
    ```bash
    python3 manage.py install_plugins reporting_dashboard
    ```
3.  Run database migrations to create the necessary tables for the plugin:
    ```bash
    python3 manage.py migrate reporting_dashboard
    ```
4.  Restart your Janeway server.

## Configuration

1.  Log in to the Janeway manager interface as a superuser.
2.  Navigate to the "Plugins" section.
3.  Click on "Reporting Dashboard" to access the dashboard.
4.  Click the "Configure" link to set the time thresholds and color codes for the reports.
