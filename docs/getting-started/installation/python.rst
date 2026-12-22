.. meta::
   :description: Install the OmniCore™ RobotDriver Python package, pyomnicore-robotdriver, on Linux
                 or Windows.

Python Installation
===================

This page covers installing OmniCore™ RobotDriver for Python, a package named
``pyomnicore-robotdriver``, from a wheel with ``pip`` on Ubuntu or Windows.

Download RobotDriver
--------------------

Check the supported platforms and versions in :doc:`../compatibility` before installing.

Extract your platform ZIP from the :ref:`ABB Library downloads <compatibility-downloads>`.
In ``python/``, extract the ZIP for your CPython version and build.

Install RobotDriver
-------------------

On Windows, the wheel uses the Microsoft Visual C++ v14 runtime (x64).
If a compatible version is already installed, continue below. Otherwise, install the
`Microsoft Visual C++ Redistributable (x64) <https://aka.ms/vs/17/release/vc_redist.x64.exe>`_.

1. Create a virtual environment and activate it:

   .. tab-set::
      :sync-group: os

      .. tab-item:: Linux
         :sync: linux

         .. code-block:: bash

            python3 -m venv .venv
            source .venv/bin/activate

      .. tab-item:: Windows
         :sync: windows

         .. code-block:: powershell

            python -m venv .venv
            .venv\Scripts\activate

2. Install the wheel with ``pip``:

   .. code-block:: bash

      pip install <path-to-wheel>

3. Check the installation. The package is imported as ``pyomnicore_robotdriver``, with an
   underscore:

   .. code-block:: bash

      python -c "import pyomnicore_robotdriver"

Running the Examples
--------------------

The ``examples/`` folder beside the wheel contains the example source code.

Set up the controller as in :doc:`../system-setup/index` before running one.

1. Activate the virtual environment where the wheel is installed.
2. Open the ``examples/`` folder in the same terminal.
3. Set the username and password of a user on the controller:

   .. tab-set::
      :sync-group: os

      .. tab-item:: Linux
         :sync: linux

         .. code-block:: bash

            export OMNICORE_USERNAME=<username>
            export OMNICORE_PASSWORD=<password>

      .. tab-item:: Windows
         :sync: windows

         .. code-block:: powershell

            $env:OMNICORE_USERNAME = "<username>"
            $env:OMNICORE_PASSWORD = "<password>"

4. Run an example as a module, named by its folder and file, so it finds the helpers it shares
   with the other examples:

   .. code-block:: bash

      python -m state.get_state <robot-ip> <path-to-certs> <egmc-port>

.. tip::

   For a Virtual Controller, also set ``OMNICORE_RWS_PORT`` to its RWS port. See
   :doc:`../system-setup/virtual-controller`.
