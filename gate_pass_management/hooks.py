app_name = "gate_pass_management"
app_title = "Gate Pass Management"
app_publisher = "Innosphereconsulting"
app_description = "Gate Pass Management"
app_email = "info@innosphereconsulting.in"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "gate_pass_management",
# 		"logo": "/assets/gate_pass_management/logo.png",
# 		"title": "Gate Pass Management",
# 		"route": "/gate_pass_management",
# 		"has_permission": "gate_pass_management.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `gate_pass_management/dock/gate_pass_management/gate_pass_management.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/gate_pass_management/css/gate_pass_management.css"
# app_include_js = "/assets/gate_pass_management/js/gate_pass_management.js"

# include js, css files in header of web template
# web_include_css = "/assets/gate_pass_management/css/gate_pass_management.css"
# web_include_js = "/assets/gate_pass_management/js/gate_pass_management.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "gate_pass_management/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "gate_pass_management/public/icons.svg"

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

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "gate_pass_management.utils.jinja_methods",
# 	"filters": "gate_pass_management.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "gate_pass_management.install.before_install"
# after_install = "gate_pass_management.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "gate_pass_management.uninstall.before_uninstall"
# after_uninstall = "gate_pass_management.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "gate_pass_management.utils.before_app_install"
# after_app_install = "gate_pass_management.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "gate_pass_management.utils.before_app_uninstall"
# after_app_uninstall = "gate_pass_management.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "gate_pass_management.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "gate_pass_management.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "gate_pass_management.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["gate_pass_management.search.awesomebar_results"]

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

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"gate_pass_management.tasks.all"
# 	],
# 	"daily": [
# 		"gate_pass_management.tasks.daily"
# 	],
# 	"hourly": [
# 		"gate_pass_management.tasks.hourly"
# 	],
# 	"weekly": [
# 		"gate_pass_management.tasks.weekly"
# 	],
# 	"monthly": [
# 		"gate_pass_management.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "gate_pass_management.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "gate_pass_management.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "gate_pass_management.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "gate_pass_management.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["gate_pass_management.utils.before_request"]
# after_request = ["gate_pass_management.utils.after_request"]

# Job Events
# ----------
# before_job = ["gate_pass_management.utils.before_job"]
# after_job = ["gate_pass_management.utils.after_job"]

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
# 	"gate_pass_management.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


# Gate Pass form
app_include_js = "/assets/gate_pass_management/js/gate_pass_utils.js"
app_include_css = "gate_pass_management.bundle.css"
doctype_js = {
	"Gate Pass": "public/js/gate_pass.js",
	"Delivery Note": "public/js/view_gate_pass.js",
	"Stock Entry": "public/js/view_gate_pass.js",
	"Purchase Receipt": "public/js/view_gate_pass.js",
	"Purchase Invoice": "public/js/view_gate_pass.js",
}

# Quantity limits, checked on the app's own Gate Pass only
doc_events = {
	"Gate Pass": {
		"validate": "gate_pass_management.utils.quantity_limits.validate",
		"before_submit": "gate_pass_management.utils.quantity_limits.before_submit",
	},
}

permission_query_conditions = {
	"Gate Pass": "gate_pass_management.utils.permissions.gate_pass_query_conditions",
}
has_permission = {
	"Gate Pass": "gate_pass_management.utils.permissions.gate_pass_has_permission",
}


fixtures = [
    {
        "dt": "Role",
        "filters": [["name", "in", [
            "Gate Pass Operator",
            "Gate Pass User",
            "Gate Pass Manager",
            "Gate Pass Auditor"
        ]]]
    },
    {
        "dt": "Gate Pass Purpose",
        "filters": [["name", "in", [
            "Purchase Delivery",
            "Sales Dispatch",
            "Job Work - Send to Subcontractor",
            "Job Work - Receive Back",
            "Stock Transfer",
            "Customer Return",
            "Supplier Return",
            "Sample Dispatch",
            "Repair and Maintenance",
            "Returned After Repair",
            "Tools, Dies and Cylinders on Loan",
            "Scrap Disposal",
            "Asset Movement",
            "Visitor or Vendor Visit",
            "Vehicle Entry Only"
        ]]]
    }
]