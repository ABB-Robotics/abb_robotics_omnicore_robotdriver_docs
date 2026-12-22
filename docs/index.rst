.. meta::
   :description: OmniCore™ RobotDriver is a C++ and Python client library for building applications
                 that command, guide and monitor robots from an external PC through the OmniCore™
                 controller.

OmniCore™ RobotDriver
=====================

OmniCore™ RobotDriver is a C++ and Python client library for building applications that command,
guide and monitor robots from an external PC through the OmniCore controller. Use it to
connect your own software, such as a vision system, a motion planner or an operator interface.

.. image:: _static/img/robotdriver-banner.png
   :alt: OmniCore™ RobotDriver with three ABB PoWa robot arms.
   :width: 100%

Where to Start
--------------

.. grid:: 1 3 3 3
   :gutter: 3

   .. grid-item-card:: Quick Start
      :link: getting-started/quick-start
      :link-type: doc

      Install and set up RobotDriver, then run a first program.

   .. grid-item-card:: User Guide
      :link: user-guide/controller-state
      :link-type: doc

      How each feature works, and how to use it.

   .. grid-item-card:: Examples
      :link: examples/reading-data/index
      :link-type: doc

      Programs for common tasks.

.. toctree::
   :maxdepth: 1
   :caption: Overview
   :hidden:

   getting-started/overview
   safety
   getting-started/compatibility
   releases/changelog

.. toctree::
   :maxdepth: 1
   :caption: Installation
   :hidden:

   getting-started/installation/cpp
   getting-started/installation/python
   getting-started/system-setup/index
   getting-started/quick-start

.. toctree::
   :maxdepth: 1
   :caption: User Guide
   :hidden:

   user-guide/controller-state
   user-guide/command-stream/index
   user-guide/position-guidance/index
   user-guide/online-switching
   user-guide/position-stream
   user-guide/digital-io
   user-guide/recovery

.. toctree::
   :maxdepth: 1
   :caption: Examples
   :hidden:

   examples/reading-data/index
   examples/basic-motion/index
   examples/position-guidance/index
   examples/digital-io/index
   examples/error-handling/index
