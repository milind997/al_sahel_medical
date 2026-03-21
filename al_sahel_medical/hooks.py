app_name = "al_sahel_medical"
app_title = "al_sahel_medical"
app_publisher = "al_sahel_medical"
app_description = "al_sahel_medical"
app_email = "al_sahel_medical753@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "al_sahel_medical",
# 		"logo": "/assets/al_sahel_medical/logo.png",
# 		"title": "al_sahel_medical",
# 		"route": "/al_sahel_medical",
# 		"has_permission": "al_sahel_medical.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/al_sahel_medical/css/al_sahel_medical.css"
# app_include_js = "/assets/al_sahel_medical/js/al_sahel_medical.js"

# include js, css files in header of web template
# web_include_css = "/assets/al_sahel_medical/css/al_sahel_medical.css"
# web_include_js = "/assets/al_sahel_medical/js/al_sahel_medical.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "al_sahel_medical/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

doctype_js = {"Delivery Note" : "public/js/delivery_note.js"}




# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "al_sahel_medical/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "al_sahel_medical.utils.jinja_methods",
# 	"filters": "al_sahel_medical.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "al_sahel_medical.install.before_install"
# after_install = "al_sahel_medical.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "al_sahel_medical.uninstall.before_uninstall"
# after_uninstall = "al_sahel_medical.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "al_sahel_medical.utils.before_app_install"
# after_app_install = "al_sahel_medical.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "al_sahel_medical.utils.before_app_uninstall"
# after_app_uninstall = "al_sahel_medical.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "al_sahel_medical.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }


doc_events = {
    "Maintenance Visit": {
        "validate": "al_sahel_medical.al_sahel_medical.api.maintenance_visit.set_amc_from_serial"
    }
}








# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"al_sahel_medical.tasks.all"
# 	],
# 	"daily": [
# 		"al_sahel_medical.tasks.daily"
# 	],
# 	# "hourly": [
# 	# 	"al_sahel_medical.tasks.hourly"
# 	# ],
# 	# "weekly": [
# 	# 	"al_sahel_medical.tasks.weekly"
# 	# ],
# 	# "monthly": [
# 	# 	"al_sahel_medical.tasks.monthly"
# 	# ],
# }



scheduler_events = {
    "daily": [
		"al_sahel_medical.al_sahel_medical.api.warranty.update_next_visit_date"
	],

    "cron":{
	"0 9 * * *":["al_sahel_medical.al_sahel_medical.api.warranty.update_next_visit_date"]
	}




}





# 0 9 * * *







# Testing
# -------

# before_tests = "al_sahel_medical.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "al_sahel_medical.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "al_sahel_medical.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["al_sahel_medical.utils.before_request"]
# after_request = ["al_sahel_medical.utils.after_request"]

# Job Events
# ----------
# before_job = ["al_sahel_medical.utils.before_job"]
# after_job = ["al_sahel_medical.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"al_sahel_medical.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

fixtures = [
    {
        "dt": "Workspace",
        "filters": [
            ["name", "in", [
                "Al Sahel Medical Service-Administrator"
            ]]
        ]
    }
]
