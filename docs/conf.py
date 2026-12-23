from pathlib import Path

project = "OmniCore™ RobotDriver"
author = "ABB Robotics"
copyright = "2026, ABB Robotics"

extensions = [
    "sphinx.ext.todo",
    "abb_robotics_docs_theme",
    "sphinx_design",
    "sphinx_copybutton",
    "myst_parser",
    "sphinx.ext.extlinks",
]

# :abbdoc:`3HAC032104-001` links an ABB Robotics manual by its document ID. The library resolves the
# ID to the current revision, unlike a direct PDF link, which carries an expiring signature.
extlinks = {
    "abbdoc": (
        "https://search.abb.com/library/Download.aspx?DocumentID=%s&LanguageCode=en"
        "&DocumentPartId=&Action=Launch",
        "%s",
    ),
}

# :state:`Done` marks a command state. custom.css draws it like the state boxes in the diagrams.
rst_prolog = """
.. role:: state
"""

# Unresolved content is marked with `.. todo::` so it is visible while drafting and can be
# listed in one place. The notes show only in builds from this private repository, which has the
# driver's source next to docs/. Builds from the public repository hide them.
todo_include_todos = (Path(__file__).parent.parent / "omnicore_robotdriver").is_dir()

# .rst is the house style; .md is accepted for pages imported from the repo.
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}

master_doc = "index"
language = "en"
# Migration Notes has no sections until a release has a breaking change. See the documentation
# guide for how to bring it back.
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "releases/migration-notes.rst",
    "internal/**",
]

# The shared ABB Robotics theme sets the logo, colours, footer and sidebar options.
html_theme = "abb_robotics"
html_title = "OmniCore™ RobotDriver"
# Hide the sidebar version menu: there is one version, and its project links are private.
html_theme_options = {"flyout_display": "hidden"}
templates_path = ["_templates"]

# Matches UR: hide the "View page source" link and the Sphinx footer credit.
html_show_sourcelink = False
html_show_sphinx = False

# Fixes to the theme's styles, such as the space below centered figures.
html_static_path = ["_static"]
html_css_files = ["custom.css"]

html_context = {
    "display_github": True,
    "github_user": "ABB-Robotics",
    "github_repo": "abb_robotics_omnicore_robotdriver_docs",
    "github_version": "main",
    "conf_py_path": "/docs/",
}

# Don't copy line numbers or shell prompts out of code blocks.
copybutton_exclude = ".linenos, .gp"
