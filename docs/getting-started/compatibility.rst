.. meta::
   :description: The RobotWare versions each OmniCore™ RobotDriver release supports, and the
                 platforms and Python versions it runs on.

Compatibility
=============

Check that the controller and the external computer meet these requirements before you install
OmniCore™ RobotDriver.

Supported RobotWare Versions
----------------------------

This table lists compatibility for public OmniCore™ RobotDriver releases.

.. list-table::
   :header-rows: 1

   * - OmniCore™ RobotDriver version
     - RobotWare version
   * - 0.6.0
     - 8.3.1

Supported Platforms
-------------------

.. list-table::
   :header-rows: 1
   :stub-columns: 1

   * - Platform
     - Supported architectures
     - C++ package
   * - Ubuntu 22.04 (Jammy)
     - ``amd64``, ``arm64``
     - ``.deb``
   * - Ubuntu 24.04 (Noble)
     - ``amd64``, ``arm64``
     - ``.deb``
   * - Ubuntu 26.04 (Resolute)
     - ``amd64``, ``arm64``
     - ``.deb``
   * - Windows (Visual Studio 2022)
     - ``x64`` only
     - ``.zip``

Python wheels are available for all listed platforms and require CPython 3.9 or later.

.. _compatibility-downloads:

Download RobotDriver
--------------------

Choose the ABB Library download for your platform. Extract the platform ZIP, then open
``cpp/`` for C++ packages or ``python/`` for Python packages. Extract the package
you need into its own folder; its examples and installation README are inside.

.. list-table::
   :header-rows: 1
   :stub-columns: 1

   * - Platform
     - ABB Library download
   * - Windows (x64)
     - `ABB Library - 9AKK108473A7356 <https://library.abb.com/d/9AKK108473A7356>`_
   * - Linux (amd64)
     - `ABB Library - 9AKK108473A7358 <https://library.abb.com/d/9AKK108473A7358>`_
   * - Linux (arm64)
     - `ABB Library - 9AKK108473A7357 <https://library.abb.com/d/9AKK108473A7357>`_
